from setuptools import find_packages, setup

package_name = 'launch_files'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/addition_demo.launch.py']),
        ('share/' + package_name + '/launch', ['launch/circle_demo.launch.py']),
        ('share/' + package_name + '/launch', ['launch/pubsub_demo.launch.py']),
        ('share/' + package_name + '/launch', ['launch/turtle_demo.launch.py']),
        ('share/' + package_name + '/launch', ['launch/all_demos.launch.py']),
        ('share/' + package_name + '/config', ['config/demo_params.yaml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='AbhijithKumble',
    maintainer_email='abhijithkumble87564@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
