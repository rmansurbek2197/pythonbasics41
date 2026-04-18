class Device:
    def __init__(self, name, status):
        self.name = name
        self.status = status

    def turn_on(self):
        self.status = True

    def turn_off(self):
        self.status = False


class Room:
    def __init__(self, name):
        self.name = name
        self.devices = []

    def add_device(self, device):
        self.devices.append(device)

    def get_devices(self):
        return self.devices


class AutomationRule:
    def __init__(self, room, device, condition):
        self.room = room
        self.device = device
        self.condition = condition

    def apply_rule(self):
        if self.condition:
            self.device.turn_on()
        else:
            self.device.turn_off()


class SmartHomeSystem:
    def __init__(self):
        self.rooms = []
        self.automation_rules = []

    def add_room(self, room):
        self.rooms.append(room)

    def add_automation_rule(self, automation_rule):
        self.automation_rules.append(automation_rule)

    def apply_automation_rules(self):
        for rule in self.automation_rules:
            rule.apply_rule()

    def get_rooms(self):
        return self.rooms


class Thermostat(Device):
    def __init__(self, name, status, temperature):
        super().__init__(name, status)
        self.temperature = temperature

    def set_temperature(self, temperature):
        self.temperature = temperature


class Light(Device):
    def __init__(self, name, status, brightness):
        super().__init__(name, status)
        self.brightness = brightness

    def set_brightness(self, brightness):
        self.brightness = brightness


def main():
    smart_home_system = SmartHomeSystem()

    kitchen = Room("Kitchen")
    living_room = Room("Living Room")

    smart_home_system.add_room(kitchen)
    smart_home_system.add_room(living_room)

    thermostat = Thermostat("Thermostat", False, 20)
    light = Light("Light", False, 50)

    kitchen.add_device(thermostat)
    kitchen.add_device(light)

    automation_rule = AutomationRule(kitchen, thermostat, True)
    smart_home_system.add_automation_rule(automation_rule)

    smart_home_system.apply_automation_rules()

    print(thermostat.status)
    print(light.status)


if __name__ == "__main__":
    main()