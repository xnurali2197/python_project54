class JSONParser:
    def __init__(self, json_string):
        self.json_string = json_string

    def parse(self):
        json_dict = {}
        current_key = None
        current_value = None
        in_string = False
        in_array = False
        array_values = []
        current_array = None
        for char in self.json_string:
            if char == '{':
                json_dict = {}
            elif char == '}':
                if current_key:
                    if in_array:
                        json_dict[current_key] = current_array
                    else:
                        json_dict[current_key] = current_value
                return json_dict
            elif char == ':':
                current_key = current_value
                current_value = None
            elif char == ',':
                if in_array:
                    array_values.append(current_value)
                    current_value = None
                else:
                    if current_key:
                        json_dict[current_key] = current_value
                    current_key = None
                    current_value = None
            elif char == '"':
                in_string = not in_string
            elif char == '[':
                in_array = True
                current_array = []
            elif char == ']':
                in_array = False
                if current_key:
                    json_dict[current_key] = current_array
                current_array = None
            elif char == ' ':
                continue
            elif in_string:
                if current_value is None:
                    current_value = char
                else:
                    current_value += char
            elif in_array:
                if current_value is None:
                    current_value = char
                else:
                    current_value += char
            else:
                if current_value is None:
                    current_value = char
                else:
                    current_value += char
        return json_dict


class JSONArray:
    def __init__(self):
        self.array = []

    def add(self, value):
        self.array.append(value)

    def get(self, index):
        return self.array[index]

    def size(self):
        return len(self.array)


class JSONObject:
    def __init__(self):
        self.object = {}

    def put(self, key, value):
        self.object[key] = value

    def get(self, key):
        return self.object[key]

    def size(self):
        return len(self.object)


def main():
    json_string = '{"name": "John", "age": 30, "city": "New York"}'
    parser = JSONParser(json_string)
    json_dict = parser.parse()
    print(json_dict)

    json_array = JSONArray()
    json_array.add("apple")
    json_array.add("banana")
    json_array.add("orange")
    print(json_array.get(0))
    print(json_array.size())

    json_object = JSONObject()
    json_object.put("name", "Jane")
    json_object.put("age", 25)
    json_object.put("city", "London")
    print(json_object.get("name"))
    print(json_object.size())


if __name__ == "__main__":
    main()