import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'audio_pipeline'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name), glob('audio_pipeline/*.npy')),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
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
            'vad_node = audio_pipeline.vad_node:main',
            'transcribe_node = audio_pipeline.transcribe_node:main',
            'voice_id_node = audio_pipeline.voice_id_node:main',
        ],
    },
)
