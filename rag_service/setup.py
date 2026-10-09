from setuptools import find_packages, setup

package_name = 'rag_service'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools', 'chromadb', 'sentence-transformers'],
    zip_safe=True,
    maintainer='mario',
    maintainer_email='144474073+MaCaDo1136@users.noreply.github.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'rag_service_node = rag_service.rag_service_node:main',
        ],
    },
)
