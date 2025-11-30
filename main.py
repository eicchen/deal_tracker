from dotenv import load_dotenv
import pandas as pd
from websites.best_buy import BestBuyAPI

load_dotenv(dotenv_path='.env', override=True)

def main():
    #TODO Add a proper main function once side functions are mostly done
    pass

def fetch_sku():
    #TODO I'll reformat this to be more modular in the future, currently just calling random sku on bestbuy
    #TODO Have to add try-except once base is working for error handling
    
    api = BestBuyAPI()
    sku = 6612977

    #TODO We'll add more categories as needed
    columns_used = [
        "sku",
        "name",
        "clearance",
        "onSale",
        "regularPrice",
        "salePrice",
    ]
    product = api.get_product(sku, use_cache=True)
    filtered_product = {k: product[k] for k in columns_used}

    product_df = pd.DataFrame([filtered_product]).T
    print(product_df)

def fetch_openBox():
    api = BestBuyAPI()
    product = api.test_openBox(use_cache=True)
    
if __name__ == "__main__":      
    # main()
    fetch_openBox()
