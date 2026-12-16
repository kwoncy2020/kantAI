import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/w-304/cyk_kantAI/kantAI/my_ros_practice/01_topic_service/install/my_nodes'
