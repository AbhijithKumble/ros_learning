from setuptools import find_packages, setup

package_name = 'check_point_inside_circle'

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
            'client_node = check_point_inside_circle.client_node:main',
            'service_node = check_point_inside_circle.service_node:main',
        ],
    },
)
