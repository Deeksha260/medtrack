import json
import os
from pathlib import Path

class LocalStorage:
    """Simple file-based storage for local development without AWS"""
    
    def __init__(self, storage_dir='local_data'):
        self.storage_dir = Path(storage_dir)
        self.storage_dir.mkdir(exist_ok=True)
    
    def _get_file_path(self, table_name):
        return self.storage_dir / f"{table_name}.json"
    
    def _load_data(self, table_name):
        file_path = self._get_file_path(table_name)
        if file_path.exists():
            with open(file_path, 'r') as f:
                return json.load(f)
        return []
    
    def _save_data(self, table_name, data):
        file_path = self._get_file_path(table_name)
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def put_item(self, table_name, item):
        data = self._load_data(table_name)
        data.append(item)
        self._save_data(table_name, data)
    
    def get_item(self, table_name, key_name, key_value):
        data = self._load_data(table_name)
        for item in data:
            if item.get(key_name) == key_value:
                return item
        return None
    
    def scan(self, table_name, filter_key=None, filter_value=None):
        data = self._load_data(table_name)
        if filter_key and filter_value:
            return [item for item in data if item.get(filter_key) == filter_value]
        return data
