from setuptools import setup

package_name = 'robot_arm_pick_place'
setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[('share/ament_index/resource_index/packages', ['resource/' + package_name]), ('share/' + package_name, ['package.xml'])],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='nhat838',
    maintainer_email='nhatnguyenxuan2k5@gmail.com',
    description='Pick and place demo for the 3-DOF robot arm',
    license='MIT',
    entry_points={'console_scripts': ['pick_place_demo = robot_arm_pick_place.pick_place_demo:main']},
)
