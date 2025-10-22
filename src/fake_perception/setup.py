from setuptools import setup

package_name = 'fake_perception'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools', 'numpy'],
    zip_safe=True,
    maintainer='Falcone Racing',
    maintainer_email='you@example.com',
    description='Publishes simulated blue/yellow cone coordinates',
    license='MIT',
    entry_points={
        'console_scripts': [
            'fake_cone_publisher = fake_perception.fake_cone_publisher:main',
        ],
    },
)
