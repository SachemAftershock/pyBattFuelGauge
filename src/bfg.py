# Data storage for a single BFG

from datetime import datetime, timedelta
from enum import IntEnum
from dataclasses import dataclass, field

TIMEOUT_SECS = 5

class BatteryChargeState(IntEnum):
    INIT = 0
    DISCHARGE = 1
    CONST_I_CHARGE = 2
    CONST_V_CHARGE = 3
    TRICKLE_CHARGE = 4
    IDLE = 5
    MEASURE_OCV = 6


class BatteryManufacturer(IntEnum):
    DURACELL = 0
    ENERGIZER = 1
    INTERSTATE = 2
    MIGHTY_MAX = 3
    MK_POWERED = 4
    POWERSONIC = 5

@dataclass
class BFG:
    device_id: int                                          # Given
    serial_number: int | None = None                        # Heartbeat 1-3

    firmware_version: int | None = None                     # Heartbeat 6-7 :)
    manufacturer: BatteryManufacturer | None = None

    last_seen: datetime = field(default_factory=datetime.now)

    current_ma: int | None = None                       # Battery Power 0-3
    voltage_mv: int | None = None                       # Battery Power 4-5
    dod_mah: int | None = None                          # Battery Power 6-7 :)

    soc_mah: int | None = None                          # State of Charge 0-1
    effective_capacity_mah: int | None = None           # State of Charge 2-3
    charge_state: BatteryChargeState | None = None      # State of Charge 4
    dod_j: int | None = None                            # State of Charge 5-7

    age: timedelta | None = None                        # Battery Health 0-3
    capacity_mah: int | None = None                     # Battery Health 4-6
    num_cycles: int | None = None                       # Battery Health 6-7 :)

    match_min_current_ma: int | None = None             # Match Current 0-3
    match_max_current_ma: int | None = None             # Match Current 4-7

    match_min_voltage_mv: int | None = None             # Match Charge 0-1
    match_max_voltage_mv: int | None = None             # Match Charge 2-3
    cycle_min_dod_ma: int | None = None                 # Match Charge 4-5
    cycle_max_dod_ma: int | None = None                 # Match Charge 6-7 :)

    match_charge_time: timedelta | None = None          # Match Time 0-3 - seconds
    match_discharge_time: timedelta | None = None       # Match Time 4-7 - seconds

    match_start_dod_j: int | None = None                # Match Delta Energy 0-1 - 128 J/bit
    match_end_dod_j: int | None = None                  # Match Delta Energy 2-3 - 128 J/bit
    match_start_volts_mv: int | None = None             # Match Delta Energy 4-5
    battery_mfg: BatteryManufacturer | None = None      # Match Delta Energy 6

    match_start_dod_mah: int | None = None               # Match Delta Charge 0-1
    match_end_dod_mah: int | None = None                 # Match Delta Charge 2-3
    match_duration: timedelta | None = None             # Match Delta Charge 4-7 - seconds? undocumented

    match_rms_current_ma: int | None = None             # RMS Current 0-3
    cycle_rms_current_ma: int | None = None             # RMS Current 4-7

    cycle_min_current_ma: int | None = None             # Last Cycle Current 0-3
    cycle_max_current_ma: int | None = None             # Last Cycle Current 4-7

    cycle_min_volts_mv: int | None = None               # Last Cycle Charge 0-1
    cycle_max_volts_mv: int | None = None               # Last Cycle Charge 2-3
    cycle_min_dod_mah: int | None = None                # Last Cycle Charge 4-5
    cycle_max_dod_mah: int | None = None                # Last Cycle Charge 6-7 :)

    cycle_charge_time: timedelta | None = None          # Last Cycle Time 0-3 - seconds
    cycle_discharge_time: timedelta | None = None       # Last Cycle Time 4-7 - seconds

    cycle_min_dod_j: int | None = None                  # Last Cycle Energy 0-1 - 128 J/bit
    cycle_max_dod_j: int | None = None                  # Last Cycle Energy 2-3 - 128 J/bit
    cycle_start_volts_mv: int | None = None             # Last Cycle Energy 4-5
    design_capacity_ma: int | None = None                  # Last Cycle Energy 6-7 :) - Assuming ma

    current_offset: int | None = None                   # Calibration 0-3
    current_gain: int | None = None                     # Calibration 4-7

    nickname_one: str | None = None                     # Nickname 1 0-7
    nickname_two: str | None = None                     # Nickname 2 0-2

    @property
    def nickname(self) -> str:
        return (self.nickname_one or "") + (self.nickname_two or "")

    @property
    def connected(self) -> bool:
        return (datetime.now() - self.last_seen) < timedelta(seconds=TIMEOUT_SECS)
