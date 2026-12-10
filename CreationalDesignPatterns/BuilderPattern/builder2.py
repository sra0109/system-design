from abc import ABC, abstractmethod
#Product
class APIRequest:
    def __init__(self):
        self.url = None
        self.http_method = None 
        self.headers = None 

    def __str__(self):
        return f"the API is being called with {self.url}, {self.http_method}, {self.headers}"


class APIRequestBuilderInterface(ABC):
    @abstractmethod
    def set_url(self, url):
        pass

    @abstractmethod
    def set_headers(self, headers):
        pass

    @abstractmethod
    def set_http_method(self, http_method):
        pass

class APIRequestBuilder(APIRequestBuilderInterface):
    def __init__(self):
        self.api = APIRequest()
    def set_url(self, url):

        self.api.url = url 
        return self 
    
    def set_headers(self, headers):
        self.api.headers = headers 
        return self 

    def set_http_method(self, http_method):
        if http_method is None:
            raise Exception("http metod cannot be none")
        self.api.http_method = http_method
        return self

    def build(self):
        if self.api.url is None:
            raise Exception("Url cannot be none")
        if self.api.http_method is None:
            raise Exception("http method cannot be none")
        return self.api
        
try:
    api_req = APIRequestBuilder()
    res1 = api_req.set_url("https://api.com").set_headers("Application/json").set_http_method("GET").build()

    api_req2 = APIRequestBuilder()
    res2 = api_req2.set_url("https://win.com").set_http_method("DELETE").build()
    print(res1)
    print(res2)
except Exception as e:
    print(f"Caught exception - {e}")