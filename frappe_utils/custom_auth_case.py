import requests

from frappe_utils.process_response import process_response


class CustomAuthCase:
    def get_token_response(self, method, url, headers):
        return getattr(self, method.lower() + "_request")(url, headers)

    def get_request(self, url, headers):
        response = process_response(requests.get(url, headers=headers))
        return response

    def post_request(self, url, headers):
        response = process_response(requests.post(url, headers=headers))
        return response

    def put_request(self, url, headers):
        response = process_response(requests.put(url=url, headers=headers))
        return response
