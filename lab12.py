import xml.etree.ElementTree as ET
import json

# a. Load data in memory
xml_file_path = 'data/commands.xml'
tree = ET.parse(xml_file_path)
root = tree.getroot()

# b. Add two additional commands
start_element = ET.Element('command')
start_element.set('type', 'start')
root.insert(0, start_element)

end_element = ET.Element('command')
end_element.set('type', 'end')
root.append(end_element)

# c. Add an index attribute 
for index, command in enumerate(root.findall('command')):
    command.set('index', str(index))

# d. Change the version attribute
root.set('version', '2.0')

# e. Update
tree.write(xml_file_path)

# f. Export
json_data = {'commands': []}

for command in root.findall('command'):
    command_data = {
        'type': command.get('type'),
        'index': int(command.get('index'))
    }
    json_data['commands'].append(command_data)

json_file_path = 'data/commands.json'
with open(json_file_path, 'w') as json_file:
    json.dump(json_data, json_file, indent=2)