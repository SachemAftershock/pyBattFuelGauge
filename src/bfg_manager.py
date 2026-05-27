from enum import IntEnum

class BfgManager:
    HEARTBEAT_BASE              = 0x1F0B0100 # Done
    POWER_BASE                  = 0x0A0B0000 # Done
    SOC_BASE                    = 0x0A0B0700 # Done
    HEALTH_BASE                 = 0x0A0B0100 # Done
    MATCH_CURRENT_BASE          = 0x0A0B0200 # Done
    MATCH_CHARGE_BASE           = 0x0A0B0300 # Done
    MATCH_TIME_BASE             = 0x0A0B0500 # Done
    MATCH_DELTA_ENERGY_BASE     = 0x0A0B0D00 # Done
    MATCH_DELTA_CHARGE_BASE     = 0x0A0B0E00 # Done
    RMS_CURRENT_BASE            = 0x0A0B0600 # Done
    LAST_CYCLE_CURRENT_BASE     = 0x0A0B0800 # Done
    LAST_CYCLE_CHARGE_BASE      = 0x0A0B0900 # Done
    LAST_CYCLE_TIME_BASE        = 0x0A0B0A00 # Done
    LAST_CYCLE_ENERGY_BASE      = 0x0A0B0C00 # Done
    CALIBRATION_BASE            = 0x0A0B0B00 # Done
    NICKNAME_ONE_BASE           = 0x0A0B0F00 # Done
    NICKNAME_TWO_BASE           = 0x0A0B1000 # Done

    CONFIG_ID                   = 0x1F0B03FF

    class CommandByte(IntEnum):
        UNLOCK =        0xA
        SET_DEVICE_ID = 0xC
        IDENTIFY =      0xD
    
    SET_NICKNAME_ONE_BASE       = 0X0A0B2000
    SET_NICKNAME_TWO_BASE       = 0X0A0B2100

    MFG_SN                      = 0x130

