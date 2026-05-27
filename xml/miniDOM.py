# ----------------------------
# Creating an XML File with minidom
# ----------------------------

import xml.dom.minidom as minidom

# Create a new XML document
doc = minidom.Document()
print("Created a new XML document.")

# Create a root element
root = doc.createElement("root")
doc.appendChild(root)
print("Added root element:", root.nodeName)

# Create a child element
child = doc.createElement("child")
child.appendChild(doc.createTextNode("Hello, World!"))
root.appendChild(child)
print("Added child element with text:", child.firstChild.nodeValue)

# Write the XML to a file
with open("output.xml", "w") as file:
    file.write(doc.toprettyxml(indent=" "))
print("\nXML file 'output.xml' has been created successfully!")
