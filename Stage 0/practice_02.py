import yaml
from pathlib import Path

if __name__=="__main__":
    config_path = Path("config.yml")

    if config_path.exists():
        with config_path.open('r',encoding='UTF-8') as f:
            config = yaml.safe_load(f) or {}
    else:
        config = {}

    config.setdefault('server',{})
    config['server']['port'] = 8000

    with config_path.open('w',encoding='UTF-8') as f:
        yaml.safe_dump(config, f, allow_unicode=True, sort_keys=False)

   