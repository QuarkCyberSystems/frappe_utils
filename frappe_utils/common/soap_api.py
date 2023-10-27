import zeep


class SoapAPIClient:
    def __init__(self, wsdl_url, method, params):
        self.wsdl_url = wsdl_url
        self.method = method
        self.params = params

    def execute(self):
        client = zeep.Client(wsdl=self.wsdl_url)

        # Call the SOAP API method and pass any required parameters
        response = client.service[self.method](*self.params)

        # Convert the SOAP response to python dict
        response_dict = zeep.helpers.serialize_object(response)

        return response_dict
