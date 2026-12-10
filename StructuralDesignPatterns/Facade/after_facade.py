'''
Facade → Simplifies interaction with multiple services.
Provide a simplified interface to a complex subsystem.
A Facade is a single entry point that hides the complexity of multiple classes or services behind a simple interface.
'''
class VulnerabilityAPI:
    def fetch_data(self):
        print("Fetching vulnerability data")
        return [{"id": 1, "severity": "high"}]


class DataTransformer:
    def transform(self, data):
        print("Transforming data")
        return data


class S3Service:
    def upload(self, data):
        print("Uploading data to S3")


class ReportRepository:
    def update_status(self):
        print("Updating report status")


# Facade
class VulnerabilityReportFacade:

    def __init__(self):
        self.api = VulnerabilityAPI()
        self.transformer = DataTransformer()
        self.s3 = S3Service()
        self.repository = ReportRepository()

    def generate_report(self):

        data = self.api.fetch_data()

        transformed_data = self.transformer.transform(data)

        self.s3.upload(transformed_data)

        self.repository.update_status()

        return "Report generated successfully"


# FastAPI endpoint or client
report_service = VulnerabilityReportFacade()

result = report_service.generate_report()

print(result)
