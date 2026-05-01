# MultiThreadedExecutor — ROS2

Node ROS2 avec deux callbacks s'exécutant en parallèle grâce à `MultiThreadedExecutor` et `ReentrantCallbackGroup` :
- Callback **rapide** : toutes les 50 ms
- Callback **lent** : toutes les 500 ms (simule un traitement de 300 ms)

Sans `MultiThreadedExecutor`, le callback lent bloquerait le callback rapide. Avec, ils s'exécutent simultanément.

## Prérequis

- ROS2 Jazzy
- Package : `rclpy`

## Structure

```
src/
└── multithreaded_executor/
    └── multithreaded_executor/
        └── dual_callback_node.py   # Node avec 2 timers + MultiThreadedExecutor
```

## Installation et build

```bash
source /opt/ros/jazzy/setup.bash

git clone https://github.com/Mehdi-Robotics/MultiThreadedExecutor.git
cd MultiThreadedExecutor

colcon build
source install/setup.bash
```

## Lancement

```bash
ros2 run multithreaded_executor dual_callback_node
```

## Comportement attendu

Les deux callbacks s'exécutent **en parallèle** — le `[FAST]` continue à tourner pendant que le `[SLOW]` traite :

```
[dual_callback_node] DualCallbackNode prêt — fast: 50ms | slow: 500ms
[dual_callback_node] [FAST] tick 50ms
[dual_callback_node] [FAST] tick 50ms
...
[dual_callback_node] [SLOW] début traitement lourd...
[dual_callback_node] [FAST] tick 50ms   ← continue pendant le traitement lent
[dual_callback_node] [FAST] tick 50ms
[dual_callback_node] [FAST] tick 50ms
[dual_callback_node] [SLOW] traitement terminé
...
```

Sans `MultiThreadedExecutor` (avec `SingleThreadedExecutor`), les `[FAST]` seraient bloqués pendant les 300 ms du traitement lent.
