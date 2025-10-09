from setuptools import find_packages, setup

package_name = 'param_nodes'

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
            'add_service = param_nodes.add_service:main',
            'add_client = param_nodes.add_client:main',
            'circle_service = param_nodes.circle_service:main',
            'circle_client = param_nodes.circle_client:main',
            'publisher = param_nodes.publisher:main',
            'subscriber = param_nodes.subscriber:main',
            'turtle_controller = param_nodes.turtle_controller:main',
        ],
    },
)
