
class IReports:
    def get_json_data(self, data):
        pass


class XmlDataProvider:

    def get_xml_data(self, data):
        sep = data.index(':')

        name = data[:sep]
        id = data[sep + 1:]

        return (
            f"<user>"
            f"<name>{name}</name>"
            f"<id>{id}</id>"
            f"</user>"
        )


class XmlDataProviderAdapter(IReports):

    def __init__(self, provider):
        self.xml_provider = provider

    def get_json_data(self, data):
        xml = self.xml_provider.get_xml_data(data)

        start_name = xml.index("<name>") + 6
        end_name = xml.index("</name>")
        name = xml[start_name:end_name]

        start_id = xml.index("<id>") + 4
        end_id = xml.index("</id>")
        id = xml[start_id:end_id]

        return f'{{"name":"{name}", "id":{id}}}'


class Client:

    def get_report(self, report, raw_data):
        print("Processed JSON:", report.get_json_data(raw_data))


if __name__ == "__main__":
    xml_provider = XmlDataProvider()
    adapter = XmlDataProviderAdapter(xml_provider)

    raw_data = "Alice:42"

    client = Client()
    client.get_report(adapter, raw_data)
