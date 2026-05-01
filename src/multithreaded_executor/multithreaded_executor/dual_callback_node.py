import time

import rclpy
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node


class DualCallbackNode(Node):
    def __init__(self):
        super().__init__('dual_callback_node')

        # ReentrantCallbackGroup : permet l'exécution simultanée des callbacks du même groupe
        group = ReentrantCallbackGroup()

        self._fast_timer = self.create_timer(
            0.05,  # 50 ms
            self._fast_callback,
            callback_group=group,
        )
        self._slow_timer = self.create_timer(
            0.5,  # 500 ms
            self._slow_callback,
            callback_group=group,
        )
        self.get_logger().info('DualCallbackNode prêt — fast: 50ms | slow: 500ms')

    def _fast_callback(self):
        self.get_logger().info('[FAST] tick 50ms')

    def _slow_callback(self):
        self.get_logger().info('[SLOW] début traitement lourd...')
        time.sleep(0.3)  # Simule un traitement de 300ms sans bloquer le fast callback
        self.get_logger().info('[SLOW] traitement terminé')


def main(args=None):
    rclpy.init(args=args)
    node = DualCallbackNode()

    # 4 threads : le slow callback ne bloque pas les fast callbacks
    executor = MultiThreadedExecutor(num_threads=4)
    executor.add_node(node)

    try:
        executor.spin()
    finally:
        executor.shutdown()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
