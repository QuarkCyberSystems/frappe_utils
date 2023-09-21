import requests

from frappe_utils.process_response import process_response


class CustomAuthHttpCase:
    def get_token_response(self, method, url, headers, cookies):
        return getattr(self, method.lower())(url, headers, cookies)

    def get(self, url, headers, cookies):
        response = process_response(
            requests.get(url, headers=headers, cookies=cookies)
        )  # noqa: 501
        return response

    def post(self, url, headers, cookies):
        response = process_response(
            requests.post(url, headers=headers, cookies=cookies)
        )
        return response

    def put(self, url, headers, cookies):
        response = process_response(
            requests.put(url=url, headers=headers, cookies=cookies)
        )
        return response
