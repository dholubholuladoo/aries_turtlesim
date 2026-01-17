from setuptools import find_packages, setup

package_name = 'aries_pkg'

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
    maintainer='siddhi-jha',
    maintainer_email='siddhi-jha@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'draw_shapes = aries_pkg.draw_shapes:main',
            'multi_turtle = aries_pkg.multi_turtle_shapes:main',
        ],
    },
)
