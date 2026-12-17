def test_create_customer(client):
    response = client.post(
        "/customers/",
        headers={
            "x-api-key": "my_secret_customer_api_key"
        },
        json={
            "name": "king",
            "email": "king@gmail.com",
            "phone": "9876543210",
            "city": "Chennai"
        }
    )

    print("Status:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 201


def test_get_customers(client):
    response = client.get(
        "/customers/",
        headers={
            "x-api-key": "my_secret_customer_api_key"
        }
    )

    print("Status:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 200