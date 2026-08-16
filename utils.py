import logging
# small cleanup
import os

logger = logging.getLogger(__name__)

# small cleanup
def load_config(file_path: str):
    config = {}
    with open(file_path, 'r') as file:
        for line in file:
            key, value = line.strip().split('=')
            config[key] = value
    return config

# minor polish
def save_config(file_path: str, config: dict):
    with open(file_path, 'w') as file:
        for key, value in config.items():
            file.write(f'{key}={value}\n')