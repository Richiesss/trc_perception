"""周辺認識：障害物検出（LiDAR の点群 → 地面を取り除く → 障害物・前方距離・停止信号）。

  ros2 launch trc_perception perception.launch.py
  ros2 launch trc_perception perception.launch.py stop_distance:=1.0

前方の障害物で前進を止める安全停止は、走行計画・追従（trc_navigation）が /perception/obstacles/stop を見てやる
（ハード担当の設計資料 ros2-topics.md で、/cmd_vel_auto を出すのは走行計画・追従のため）。

出力は trc_perception/obstacle_detector_node.py の説明を参照。
base_link と点群の座標系の TF（取付位置）が必要なので、localization.launch.py などと一緒に起動する。
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('cloud_topic', default_value='/unilidar/cloud'),
        DeclareLaunchArgument('stop_distance', default_value='1.5',
                              description='前方の障害物がこれより近いと /perception/obstacles/stop を true にする [m]'),
        DeclareLaunchArgument('corridor_width', default_value='1.0',
                              description='前方を見る帯の幅 [m]（ローバーの幅＋余裕）'),
        DeclareLaunchArgument('imu_topic', default_value='/unilidar/imu',
                              description='車体の傾きを求める IMU（加速度計）'),
        Node(
            package='trc_perception', executable='obstacle_detector_node', name='obstacle_detector',
            parameters=[{
                'stop_distance': LaunchConfiguration('stop_distance'),
                'corridor_width': LaunchConfiguration('corridor_width'),
            }],
            remappings=[('pointcloud', LaunchConfiguration('cloud_topic')),
                        ('imu', LaunchConfiguration('imu_topic'))],
        ),
    ])
