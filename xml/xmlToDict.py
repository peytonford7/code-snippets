# ----------------------------
# Creating an XML File with xmltodict
# ----------------------------

import xmltodict

# Create dictionary
data = {
    "root": {
        "child": "Hello, World!"
    }
}

# Convert dictionary to XML string
xml_string = xmltodict.unparse(data, pretty=True)

# Write XML string to a file
with open("output.xml", "w") as file:
    file.write(xml_string)

print("XML file 'output.xml' has been created successfully!")
