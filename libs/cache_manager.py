from pathlib import Path
import json

#TODO: Perhaps a running list of oldest file so it's easier to find files which have to be removed
#TODO: FUnc to check expiry date for cache 
#TODO: Might consider paring down responses to values we care about before storing to save space

class CacheManager:
    def __init__(self, source_name = 'default'):
        self.cache_dir = Path('response_cache') / source_name
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        
    # Returns 1 is data is cached, 0 if it's already cached.
    def cache_into(self, sku, data):
        cache_file = self.cache_dir / f'{sku}.json'
        if cache_file.exists():
            return 0
        
        with open(cache_file, "w+") as f:
            try:
                json.dump(data, f, indent=2)
            except ValueError as e:
                #not a json
                raise e(f"Fetched API response for SKU {sku} is not JSON-formatted")
        return 1

    def get(self, sku):
        cache_file = self.cache_dir / f'{sku}.json'
        if not cache_file.exists():
            raise ValueError(f"Cache file for SKU {sku} does not exist")

        with open(cache_file, 'r') as f:
            response = json.load(f)

        return response
    
    