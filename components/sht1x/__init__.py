import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import sensor
from esphome.const import (
    CONF_HUMIDITY,
    CONF_ID,
    CONF_TEMPERATURE,
    DEVICE_CLASS_HUMIDITY,
    DEVICE_CLASS_TEMPERATURE,
    STATE_CLASS_MEASUREMENT,
    UNIT_CELSIUS,
    UNIT_PERCENT,
)

CONF_DATA_PIN = "data_pin"
CONF_CLOCK_PIN = "clock_pin"

sht1x_ns = cg.esphome_ns.namespace("sht1x")
SHT1XComponent = sht1x_ns.class_("SHT1XComponent", cg.PollingComponent)

CONFIG_SCHEMA = (
    cv.Schema(
        {
            cv.GenerateID(): cv.declare_id(SHT1XComponent),
            cv.Required(CONF_DATA_PIN): cv.int_,
            cv.Required(CONF_CLOCK_PIN): cv.int_,
            cv.Optional(CONF_HUMIDITY): sensor.sensor_schema(
                kind=sensor.HUMIDITY
            ),
            cv.Optional(CONF_TEMPERATURE): sensor.sensor_schema(
                kind=sensor.TEMPERATURE
            ),
        }
    )
    .extend(cv.polling_component_schema("60s"))
)

async def to_code(config: ConfigType) -> None:
    var = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(var, config)

    cg.add(var.set_data(config[CONF_DATA_PIN]))
    cg.add(var.set_clock(config[CONF_CLOCK_PIN]))

    await sensor.sub_sensors(config, hub=var).each(CONF_TEMPERATURE, CONF_HUMIDITY)
