from ETL.Extract import product_extract,user_extract
from ETL.load import load_to_postgres
from ETL.transform import Transfrom_product, Transform_user

def ETL_pip():
    print("Etl starts here")

    product_df=product_extract()
    User_df=user_extract()

    clean_product=Transfrom_product(product_df)
    cleam_user=Transform_user(User_df)

    load_to_postgres(clean_product,'products')
    load_to_postgres(cleam_user,'users')
    print("pipline finished the job")



if __name__=="__main__":
    print("code start ")
    ETL_pip()
