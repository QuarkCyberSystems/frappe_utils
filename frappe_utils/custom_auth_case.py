import requests

from frappe_utils.process_response import process_response


class CustomAuthHttpCase:
    def get_token_response(self, method, url, headers):
        return getattr(self, method.lower())(url, headers)

    def get(self, url, headers):
        response = process_response(requests.get(url, headers=headers))
        return response

    def post(self, url, headers):
        response = process_response(requests.post(url, headers=headers))
        return response

    def put(self, url, headers):
        response = process_response(requests.put(url=url, headers=headers))
        return response
