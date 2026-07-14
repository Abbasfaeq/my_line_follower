from setuptools import find_packages, setup

package_name = 'my_line_follower'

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
    maintainer='abbas',
    maintainer_email='abbasfayeqsultan@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
    'console_scripts': [
        'camera_viewer = my_line_follower.camera_viewer:main',
        'manual_control = my_line_follower.manual_control:main',
        'cv_drive = my_line_follower.cv_drive:main',
    ],
},
)
