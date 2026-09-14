import config

config.conf.spec["clashControl"] = {
    "clash_base_url": 'string(default="http://127.0.0.1:9090")',
    "clash_secret": 'string(default="")',
    "clash_modes": 'string(default="")',
}


def get_config():
    return config.conf["clashControl"]
