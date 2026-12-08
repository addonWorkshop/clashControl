import config

_section_name = "clashControl"
config.conf.spec[_section_name] = {
    "clash_base_url": 'string(default="http://127.0.0.1:9090")',
    "clash_secret": 'string(default="")',
    "clash_modes": 'string(default="")',
}


class AddonConfig:
    def __init__(self, section_name):
        self.section_name = section_name

    def __getitem__(self, key):
        return config.conf[self.section_name][key]

    def __setitem__(self, key, value):
        config.conf[self.section_name][key] = value


conf = AddonConfig(_section_name)
