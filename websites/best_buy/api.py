import requests
import os
from libs import CacheManager

class BestBuyAPI:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv('BESTBUY_API_KEY')
        self.base_url = 'https://api.bestbuy.com/v1'
        self.open_box_url = 'https://api.bestbuy.com/beta/products/openBox'
        self.cache = CacheManager('bestbuy')
    def check_cache(self, sku):
        """
        Checks cache and returns data if exists
        TODO May have to add a lifetime check too, likely as separate func
        """
        try:
            cached_data = self.cache.get(sku)
            print(f"Retrieved SKU {sku} from cache")
            return cached_data
        except ValueError:
            return None
        
    def get_product(self, sku, use_cache=True):
        """
        Retrieve product information by SKU. 
        Does not work with Open-box currently

        Args:
            sku: Product SKU number
            use_cache: Whether to use cached response if available

        Returns:
            Product data as dictionary
        """
        if use_cache and (cached_data := self.check_cache(sku)) is not None:
            return cached_data

        # Make API request
        response = requests.get(
            f'{self.base_url}/products/{sku}.json',
            params={'apiKey': self.api_key}
        )
        response.raise_for_status()

        data = response.json()

        # Cache the response
        cache_flag = self.cache.cache_into(sku, data)
        if cache_flag == 1:
            print(f"Cached new response for SKU {sku}")
        elif cache_flag == 0:
            print(f"SKU {sku} already exists in cache")
        else:
            raise ValueError(f"Error caching API response for SKU {sku}")

        return data
    
    def search_categories(self, categories = []):
        """
        Takes categories, returns SKUs which match
        """
        sku_list = []
        return sku_list
    
    #! Need to reformat to not be garbage
    def test_openBox(self, use_cache=True):
        req = requests.get(
            f'{self.open_box_url}',
            params={'apiKey': self.api_key}
        )
        req.raise_for_status()

        data = req.json()
        cache_flag = self.cache.cache_into("openBox", data)
        print(data)
        return data
        