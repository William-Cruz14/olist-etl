from script.load_dataset import load_dataset
from script.transform_dataset import transform_data
from script.format_date import format_datetime
from script.standardizing_name_city import standard_names
from script.rename_columns import renamed_columns
from script.load_database import load_dataframe

def main():
    
    print("Iniciando o processo de ETL...")
    
    # Etapa de extração dos dados
    orders_raw = load_dataset("./data/input/olist_orders_dataset.csv").drop_duplicates(subset=["order_id"])
    reviews_raw = load_dataset("./data/input/olist_order_reviews_dataset.csv").drop_duplicates(subset=["review_id"])
    payments_raw = load_dataset("./data/input/olist_order_payments_dataset.csv").drop_duplicates(subset=["order_id"])
    geolocations_raw = load_dataset("./data/input/olist_geolocation_dataset.csv", dtype={"geolocation_zip_code_prefix": str})
    customers_raw = load_dataset("./data/input/olist_customers_dataset.csv").drop_duplicates(subset=["customer_id"])
    sellers_raw = load_dataset("./data/input/olist_sellers_dataset.csv", dtype={"seller_zip_code_prefix": str})
    products_raw = load_dataset("./data/input/olist_products_dataset.csv").drop_duplicates(subset=["product_id"])
    categories_raw = load_dataset("./data/input/product_category_name_translation.csv")
    items_raw = load_dataset("./data/input/olist_order_items_dataset.csv").drop_duplicates(subset=["order_id"])

    # Etapa de transformação dos dados

    # Criação de dicionário para mapear os tipos de dados das colunas
    orders_map_dtypes = {
        "order_id": "string",
        "customer_id": "string",
        "order_status": "category"
    }

    # Transformação dos dados utilizando o dicionário de mapeamento
    orders_dtypes_done = transform_data(orders_raw, orders_map_dtypes)
    orders_clean = format_datetime(
        orders_dtypes_done, 
        ["order_purchase_timestamp", "order_approved_at", "order_delivered_carrier_date", 
        "order_delivered_customer_date", "order_estimated_delivery_date"]
    )

    # Criação de dicionário para mapear os tipos de dados das colunas
    customers_map_dtypes = {
        "customer_id": "string",
        "customer_unique_id": "string",
        "customer_zip_code_prefix": "string",
        "customer_city": "category",
        "customer_state": "category"
    }

    # Transformação dos dados utilizando o dicionário de mapeamento
    customers_dtypes_done = transform_data(customers_raw, customers_map_dtypes)
    customers_clean = standard_names(customers_dtypes_done, ["customer_city"])

    # Criação de dicionário para mapear os tipos de dados das colunas
    geolocations_map_dtypes = {
        "geolocation_zip_code_prefix": "string",
        "geolocation_lat": "float64",
        "geolocation_lng": "float64",
        "geolocation_city": "category",
        "geolocation_state": "category"
    }

    # Transformação dos dados utilizando o dicionário de mapeamento
    geolocations_dtypes_done = transform_data(geolocations_raw, geolocations_map_dtypes)
    geolocations_clean = standard_names(geolocations_dtypes_done, ["geolocation_city"])


    # Criação de dicionário para mapear os tipos de dados das colunas
    payments_map_dtypes = {
        "order_id": "string",
        "payment_sequential": "int64",
        "payment_type": "category",
        "payment_installments": "int64",
        "payment_value": "float64"
    }

    # Transformação dos dados utilizando o dicionário de mapeamento
    payments_clean = transform_data(payments_raw, payments_map_dtypes)


    # Criação de dicionário para mapear os tipos de dados das colunas
    reviews_map_dtypes = {
        "review_id": "string",
        "order_id": "string",
        "review_score": "int64",
        "review_comment_title": "string",
        "review_comment_message": "string",
    } 

    # Transformação dos dados utilizando o dicionário de mapeamento
    reviews_dtypes_done = transform_data(reviews_raw, reviews_map_dtypes) 
    reviews_clean = format_datetime(reviews_dtypes_done, ["review_creation_date", "review_answer_timestamp"])

    # Criação de dicionário para mapear as colunas do dataset de produtos
    products_columns_renamed = {
        "product_name_lenght": "product_name_length",
        "product_description_lenght": "product_description_length"
    }

    # Renomeação das colunas do dataset de produtos utilizando o dicionário de mapeamento
    products_renamed = renamed_columns(products_raw, products_columns_renamed)

    # Criação de dicionário para mapear os tipos de dados das colunas
    products_map_dtypes = {
        "product_id": "string",
        "product_category_name": "category",
        "product_name_length": "float64",
        "product_description_length": "float64",
        "product_photos_qty": "float64",
        "product_weight_g": "float64",
        "product_length_cm": "float64",
        "product_height_cm": "float64",
        "product_width_cm": "float64"
    }

    # Transformação dos dados utilizando o dicionário de mapeamento
    products_clean = transform_data(products_renamed, products_map_dtypes)

    # Criação de dicionário para mapear os tipos de dados das colunas
    sellers_map_dtypes = {
        "seller_id": "string",
        "seller_zip_code_prefix": "string",
        "seller_city": "category",
        "seller_state": "category"
    }

    # Transformação dos dados utilizando o dicionário de mapeamento
    sellers_dtypes_done = transform_data(sellers_raw, sellers_map_dtypes)
    sellers_clean = standard_names(sellers_dtypes_done, ["seller_city"])

    # Criação de dicionário para mapear os tipos de dados das colunas
    categories_map_dtypes = {
        "product_category_name": "category",
        "product_category_name_english": "category"
    }

    # Transformação dos dados utilizando o dicionário de mapeamento
    categories_clean = transform_data(categories_raw, categories_map_dtypes)

    # Criação de dicionário para mapear os tipos de dados das colunas
    items_map_dtypes = {
        "order_id": "string",
        "order_item_id": "int64",
        "product_id": "string",
        "seller_id": "string",
        "price": "float64",
        "freight_value": "float64"
    }

    # Transformação dos dados utilizando o dicionário de mapeamento
    items_dtypes_done = transform_data(items_raw, items_map_dtypes)
    items_clean = format_datetime(items_dtypes_done, ["shipping_limit_date"])


    # Etapa de carga dos dados limpos

    # Exportação dos dados limpos para arquivos CSV
    categories_clean.to_csv("./data/output/categories_clean.csv", index=False)
    geolocations_clean.to_csv("./data/output/geolocations_clean.csv", index=False)
    products_clean.to_csv("./data/output/products_clean.csv", index=False)
    sellers_clean.to_csv("./data/output/sellers_clean.csv", index=False)
    customers_clean.to_csv("./data/output/customers_clean.csv", index=False)
    orders_clean.to_csv("./data/output/orders_clean.csv", index=False)
    reviews_clean.to_csv("./data/output/reviews_clean.csv", index=False)
    payments_clean.to_csv("./data/output/payments_clean.csv", index=False)
    items_clean.to_csv("./data/output/items_clean.csv", index=False)

    # Carregamento dos dados limpos para o banco de dados
    load_dataframe("categories", categories_clean)
    load_dataframe("geolocations", geolocations_clean)
    load_dataframe("products", products_clean)
    load_dataframe("sellers", sellers_clean)
    load_dataframe("customers", customers_clean)
    load_dataframe("orders", orders_clean)
    load_dataframe("order_reviews", reviews_clean)
    load_dataframe("order_payments", payments_clean)
    load_dataframe("order_items", items_clean)
    
    print("Processo de ETL concluído com sucesso!")

if __name__ == "__main__":
    main()