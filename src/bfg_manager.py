# Runtime CANbus handler to manage reading/interpreting one or more BFGs CAN messages
# PK -> ID

from enum import IntEnum
from threading import Lock
from datetime import datetime, timedelta
import can

from bfg import BFG, BatteryChargeState, BatteryManufacturer
from bfg_store import BFGStore

CONFIG_ID = 0x1F0B03FF
MFG_SN    = 0x130

class CommandByte(IntEnum):
    UNLOCK =        0xA
    SET_DEVICE_ID = 0xC
    IDENTIFY =      0xD


def _enum_or_none(enum_cls, value):
    # Unknown values (e.g. newer firmware) must not raise inside the CAN notifier thread
    try:
        return enum_cls(value)
    except ValueError:
        return None


class BfgManager:
    HEARTBEAT_BASE              = 0x1F0B01 # Done
    POWER_BASE                  = 0x0A0B00 # Done
    SOC_BASE                    = 0x0A0B07 # Done
    HEALTH_BASE                 = 0x0A0B01 # Done
    MATCH_CURRENT_BASE          = 0x0A0B02 # Done
    MATCH_CHARGE_BASE           = 0x0A0B03 # Done
    MATCH_TIME_BASE             = 0x0A0B05 # Done
    MATCH_DELTA_ENERGY_BASE     = 0x0A0B0D # Done
    MATCH_DELTA_CHARGE_BASE     = 0x0A0B0E # Done
    RMS_CURRENT_BASE            = 0x0A0B06 # Done
    LAST_CYCLE_CURRENT_BASE     = 0x0A0B08 # Done
    LAST_CYCLE_CHARGE_BASE      = 0x0A0B09 # Done
    LAST_CYCLE_TIME_BASE        = 0x0A0B0A # Done
    LAST_CYCLE_ENERGY_BASE      = 0x0A0B0C # Done
    CALIBRATION_BASE            = 0x0A0B0B # Done
    NICKNAME_ONE_BASE           = 0x0A0B0F # Done
    NICKNAME_TWO_BASE           = 0x0A0B10 # Done

    SET_NICKNAME_ONE_BASE       = 0X0A0B20
    SET_NICKNAME_TWO_BASE       = 0X0A0B21

    def __init__(self, canbus: str, store: BFGStore):
        self.bus = can.Bus(
            interface="socketcan",
            channel=canbus
        )
        self.bfgs = store.load_all()

        self._store = store
        self._lock = Lock()

        self._notifier = can.Notifier(self.bus, [self._on_message])

        self.base_handler_mapping = {
            self.HEARTBEAT_BASE: self._handle_heartbeat,
            self.POWER_BASE: self._handle_power,
            self.SOC_BASE: self._handle_soc,
            self.HEALTH_BASE: self._handle_health,
            self.MATCH_CURRENT_BASE: self._handle_match_current,
            self.MATCH_CHARGE_BASE: self._handle_match_charge,
            self.MATCH_TIME_BASE: self._handle_match_time,
            self.MATCH_DELTA_ENERGY_BASE: self._handle_match_delta_energy,
            self.MATCH_DELTA_CHARGE_BASE: self._handle_match_delta_charge,
            self.RMS_CURRENT_BASE: self._handle_rms_current,
            self.LAST_CYCLE_CURRENT_BASE: self._handle_last_cycle_current,
            self.LAST_CYCLE_CHARGE_BASE: self._handle_last_cycle_charge,
            self.LAST_CYCLE_TIME_BASE: self._handle_last_cycle_time,
            self.LAST_CYCLE_ENERGY_BASE: self._handle_last_cycle_energy,
            self.CALIBRATION_BASE: self._handle_calibration,
            self.NICKNAME_ONE_BASE: self._handle_nickname_one,
            self.NICKNAME_TWO_BASE: self._handle_nickname_two,
        }

    def close(self) -> None:
        self._notifier.stop()
        self.bus.shutdown()
        self._store.save_all(self.bfgs)


    def _on_message(self, msg: can.Message) -> None:
        can_id = msg.arbitration_id
        device_id = can_id & 0xFF
        frame_base = can_id >> 8

        data = bytes(msg.data)

        with self._lock:
            bfg = self.bfgs.setdefault(device_id, BFG(device_id=device_id, last_seen=datetime.now()))
            bfg.last_seen = datetime.now()
            
            self.base_handler_mapping.get(frame_base, lambda a, b: None)(bfg, data)


    def _handle_heartbeat(self, bfg: BFG, data) -> None:
        bfg.serial_number = int.from_bytes(data[1:4], "little")
        bfg.firmware_version = int.from_bytes(data[6:8], "little")

        self._store.save(bfg)


    def _handle_power(self, bfg: BFG, data) -> None:
        bfg.current_ma = int.from_bytes(data[0:4], "little", signed=True)
        bfg.voltage_mv = int.from_bytes(data[4:6], "little")
        bfg.dod_mah = int.from_bytes(data[6:8], "little", signed=True)


    def _handle_soc(self, bfg: BFG, data) -> None:
        bfg.soc_mah = int.from_bytes(data[0:2], "little")
        bfg.effective_capacity_mah = int.from_bytes(data[2:4], "little")
        bfg.charge_state = _enum_or_none(BatteryChargeState, data[4])
        bfg.dod_j = int.from_bytes(data[5:8], "little")


    def _handle_health(self, bfg: BFG, data) -> None:
        bfg.age = timedelta(seconds=int.from_bytes(data[0:4], "little"))
        bfg.capacity_mah = int.from_bytes(data[4:6], "little")
        bfg.num_cycles = int.from_bytes(data[6:8], "little")


    def _handle_match_current(self, bfg: BFG, data) -> None:
        bfg.match_min_current_ma = int.from_bytes(data[0:4], "little")
        bfg.match_max_current_ma = int.from_bytes(data[4:8], "little")


    def _handle_match_charge(self, bfg: BFG, data) -> None:
        bfg.match_min_voltage_mv = int.from_bytes(data[0:2], "little")
        bfg.match_max_voltage_mv = int.from_bytes(data[2:4], "little")
        bfg.cycle_min_dod_ma = int.from_bytes(data[4:6], "little")
        bfg.cycle_max_dod_ma = int.from_bytes(data[6:8], "little")


    def _handle_match_time(self, bfg: BFG, data) -> None:
        bfg.match_charge_time = timedelta(seconds=int.from_bytes(data[0:4], "little"))
        bfg.match_discharge_time = timedelta(seconds=int.from_bytes(data[4:8], "little"))


    def _handle_match_delta_energy(self, bfg: BFG, data) -> None:
        bfg.match_start_dod_j = 128 * int.from_bytes(data[0:2], "little")
        bfg.match_end_dod_j = 128 * int.from_bytes(data[2:4], "little")
        bfg.match_start_volts_mv = int.from_bytes(data[4:6], "little")
        bfg.battery_mfg = _enum_or_none(BatteryManufacturer, data[6])


    def _handle_match_delta_charge(self, bfg: BFG, data) -> None:
        bfg.match_start_dod_mah = int.from_bytes(data[0:2], "little")
        bfg.match_end_dod_mah = int.from_bytes(data[2:4], "little")
        bfg.match_duration = timedelta(seconds=int.from_bytes(data[4:8], "little"))


    def _handle_rms_current(self, bfg: BFG, data) -> None:
        bfg.match_rms_current_ma = int.from_bytes(data[0:4], "little")
        bfg.cycle_rms_current_ma = int.from_bytes(data[4:8], "little")


    def _handle_last_cycle_current(self, bfg: BFG, data) -> None:
        bfg.cycle_min_current_ma = int.from_bytes(data[0:4], "little")
        bfg.cycle_max_current_ma = int.from_bytes(data[4:8], "little")


    def _handle_last_cycle_charge(self, bfg: BFG, data) -> None:
        bfg.cycle_min_volts_mv = int.from_bytes(data[0:2], "little")
        bfg.cycle_max_volts_mv = int.from_bytes(data[2:4], "little")
        bfg.cycle_min_dod_mah = int.from_bytes(data[4:6], "little")
        bfg.cycle_max_dod_mah = int.from_bytes(data[6:8], "little")


    def _handle_last_cycle_time(self, bfg: BFG, data) -> None:
        bfg.cycle_charge_time = timedelta(seconds=int.from_bytes(data[0:4], "little"))
        bfg.cycle_discharge_time = timedelta(seconds=int.from_bytes(data[4:8], "little"))


    def _handle_last_cycle_energy(self, bfg: BFG, data) -> None:
        bfg.cycle_min_dod_j = 128 * int.from_bytes(data[0:2], "little")
        bfg.cycle_max_dod_j = 128 * int.from_bytes(data[2:4], "little")
        bfg.cycle_start_volts_mv = int.from_bytes(data[4:6], "little")
        bfg.design_capacity_ma = int.from_bytes(data[6:8], "little")


    def _handle_calibration(self, bfg: BFG, data) -> None:
        bfg.current_offset = int.from_bytes(data[0:4], "little")
        bfg.current_gain = int.from_bytes(data[4:8], "little")


    def _handle_nickname_one(self, bfg: BFG, data) -> None:
        bfg.nickname_one = data.split(b"\x00", 1)[0].decode("ascii")


    def _handle_nickname_two(self, bfg: BFG, data) -> None:
        bfg.nickname_two = data.split(b"\x00", 1)[0].decode("ascii")
