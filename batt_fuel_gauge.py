import can
from enum import IntEnum, auto

class BatteryChargeState(IntEnum):
    CONST_I_CHARGE = auto()
    CONST_V_CHARGE = auto()
    DISCHARGE = auto()
    IDLE = auto()
    INIT = auto()
    MEASURE_OCV = auto()
    TRICKLE_CHARGE = auto()


class BatteryManufacturer(IntEnum):
    DURACELL = auto()
    ENERGIZER = auto()
    INTERSTATE = auto()
    MIGHTY_MAX = auto()
    MK_POWERED = auto()
    POWERSONIC = auto()

    
class BatteryFuelGauge:
    def __init__(self, sensor_id: int, canbus: str, birate: int = 1000000):
        pass

    def get_battery_age_days(self) -> float:
        pass

    def get_battery_state(self) -> BatteryChargeState:
        pass

    def get_capacity_ah(self) -> float:
        pass

    def get_current(self) -> float:
        pass

    def get_cycle_charge_time(self) -> float:
        pass

    def get_cycle_discharge_time(self) -> float:
        pass

    def get_cycle_max_current(self) -> float:
        pass

    def get_cycle_max_dod_ah(self) -> float:
        pass

    def get_cycle_max_dod_wh(self) -> float:
        pass

    def get_cycle_max_voltage(self) -> float:
        pass

    def get_cycle_min_current(self) -> float:
        pass

    def get_cycle_min_dod_ah(self) -> float:
        pass

    def get_cycle_min_dod_wh(self) -> float:
        pass

    def get_cycle_min_voltage(self) -> float:
        pass

    def get_cycle_rms_discharge_current(self) -> float:
        pass

    def get_cycle_starting_voltage(self) -> float:
        pass

    def get_dod_ah(self) -> float:
        pass

    def get_dod_wh(self) -> float:
        pass

    def get_effective_capacity_ah(self) -> float:
        pass

    def get_firmware_version(self) -> int:
        pass

    def get_manufacturer(self) -> BatteryManufacturer:
        pass

    def get_match_charge_time(self) -> float:
        pass

    def get_match_discharge_time(self) -> float:
        pass

    def get_match_duration(self) -> float:
        pass

    def get_match_ending_charge(self) -> float:
        pass

    def get_match_ending_energy(self) -> float:
        pass

    def get_match_max_current(self) -> float:
        pass

    def get_match_max_dod_ah(self) -> float:
        pass

    def get_match_max_voltage(self) -> float:
        pass

    def get_match_min_current(self) -> float:
        pass

    def get_match_min_dod_ah(self) -> float:
        pass

    def get_match_min_voltage(self) -> float:
        pass

    def get_match_rms_discharge_current(self) -> float:
        pass

    def get_match_starting_charge(self) -> float:
        pass

    def get_match_starting_energy(self) -> float:
        pass

    def get_match_starting_voltage(self) -> float:
        pass

    def get_nickname(self) -> str:
        pass

    def get_num_cycles(self) -> int:
        pass

    def get_rated_capacity_ah(self) -> float:
        pass

    def get_remaining_charge_pct(self) -> float:
        pass

    def get_serial_number(self) -> int:
        pass

    def get_voltage(self) -> float:
        pass

    def identify_sensor(self) -> None:
        pass

    def is_connected(self) -> bool:
        pass

    def save_log(self, filename: str) -> None:
        pass

    def set_manufacturer(self, new_mfg: BatteryManufacturer) -> None:
        pass

    def set_nickname(self, new_name: str) -> None:
        pass
