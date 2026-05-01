from setuptools import find_packages, setup

package_name = 'multithreaded_executor'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Mehdi-Robotics',
    maintainer_email='mehdi-robotics@users.noreply.github.com',
    description='MultiThreadedExecutor avec ReentrantCallbackGroup — Mini Projet ROS2',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'dual_callback_node = multithreaded_executor.dual_callback_node:main',
        ],
    },
)
