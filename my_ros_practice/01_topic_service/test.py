from my_interfaces.msg import SensorData
from my_interfaces.srv import AddNumbers

msg = SensorData()
msg.name = "temperature"
msg.value = 25.5

print(msg)