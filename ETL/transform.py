import pandas as pd


def Transfrom_product(p_data):
  df = p_data.copy()

  df = df.rename(
      columns={
          'id': 'product_id',
          'title': 'product_name',
          'price': 'product_price',
          'category': 'product_category',
          'description': 'product_description',
      }
  )

  df = df[[
      'product_id',
      'product_name',
      'product_price',
      'product_category',
      'product_description',
  ]]

  df['product_price'] = df['product_price'].astype(float)

  return df


def Transform_user(U_data):
  df = U_data.copy()

  df['first_name'] = df['name'].apply(lambda x: x['firstname'])
  df['last_name'] = df['name'].apply(lambda x: x['lastname'])
  df['street'] = df['address'].apply(lambda x: x['street'])
  df['city'] = df['address'].apply(lambda x: x['city'])
  df['pincode'] = df['address'].apply(lambda x: x['zipcode'])

  df = df.rename(
      columns={'id': 'user_id', 'email': 'user_email', 'username': 'user_name'}
  )

  df = df[[
      'user_id',
      'user_name',
      'user_email',
      'first_name',
      'last_name',
      'street',
      'city',
      'pincode',
  ]]

  return df
