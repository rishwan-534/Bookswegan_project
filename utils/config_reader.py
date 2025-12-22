import yaml
import os


class ConfigReader:
    @staticmethod
    def read_config():
        # 1. Define Paths
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        config_path = os.path.join(base_path, "config", "config.yaml")
        env_path = os.path.join(base_path, "config", "environments.yaml")

        # 2. Load Global Config (config.yaml)
        with open(config_path, "r") as f:
            global_config = yaml.safe_load(f)

        # 3. Load Environment Config (environments.yaml)
        with open(env_path, "r") as f:
            env_data = yaml.safe_load(f)

        # 4. Get the active environment (e.g., "staging")
        active_env = global_config.get("env", "staging")

        if active_env not in env_data:
            raise Exception(f"Environment '{active_env}' not found in environments.yaml")

        # 5. Merge configurations
        # This puts 'base_url' from staging directly into the main config dictionary
        current_env_config = env_data[active_env]
        merged_config = {**global_config, **current_env_config}

        return merged_config