def build_documents(df):

    documents = []

    for _, row in df.iterrows():

        text = f"""
        Product: {row['product_name']}
        Category: {row['product_category']}
        Rating: {row['star_rating']}

        Review:
        {row['review_text']}
        """

        documents.append(text.strip())

    return documents