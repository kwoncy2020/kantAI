from setuptools import find_packages, setup

package_name = 'my_nodes'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='w-304',
    maintainer_email='beefbreaker2020@gmail.com',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "test_node = my_nodes.test_node:main",
            "sensor_subscriber = my_nodes.subscriber:main",
            "service_client = my_nodes.service_client:main",
            "s_client_subscriber = my_nodes.combined_node:main",
            "vision_node = my_nodes.vision_node:main",
            "action_server = my_nodes.action_server:main", 

            "qos_publisher = my_nodes.qos_publisher:main",
            "qos_subscriber = my_nodes.qos_subscriber:main",
        ],
    },
)
