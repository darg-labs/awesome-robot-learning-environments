<p align="center"><img src="assets/banner.svg" alt="awesome-robot-learning-environments: Simulators, environments and benchmarks for robot learning. Six small gridworlds run in parallel, each with an agent stepping around walls to a goal." width="100%"></p>

# Awesome Robot Learning Environments

**A curated list of open source physics simulators, reinforcement- and imitation-learning environments, benchmarks, training frameworks, sim-to-real tools, datasets and papers for embodied and robot learning.**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Links](https://github.com/darg-labs/awesome-robot-learning-environments/actions/workflows/links.yml/badge.svg)](https://github.com/darg-labs/awesome-robot-learning-environments/actions/workflows/links.yml)

[Contents](#contents) · [Disclosure](#disclosure) · [Contributing](#contributing) · [Suggest an entry](https://github.com/darg-labs/awesome-robot-learning-environments/issues/new?template=new-entry.yml) · [Discussions](https://github.com/orgs/darg-labs/discussions) · [Data (CSV)](data/corpus.csv)

**Part of the Darg Labs physical-AI corpus.** The other six lists: [Robot foundation models](https://github.com/darg-labs/awesome-robot-foundation-models) · [Robot safety](https://github.com/darg-labs/awesome-robot-safety) · [Spatial agent simulation](https://github.com/darg-labs/awesome-spatial-agent-simulation) · [Industrial AI](https://github.com/darg-labs/awesome-industrial-ai) · [Edge robot perception](https://github.com/darg-labs/awesome-edge-robot-perception) · [Warehouse simulation](https://github.com/darg-labs/awesome-warehouse-simulation).

Most robot policies are now trained, or at least tested, in simulation before they touch hardware. A **physics simulator** steps the dynamics of robots and objects, often thousands of copies at once on a GPU. A **learning environment** wraps a simulator with observations, actions, rewards and resets so that reinforcement- or imitation-learning code can use it. A **benchmark** fixes a set of tasks, demonstrations and metrics so that methods can be compared on equal terms. **Sim-to-real** tooling (robot models, controllers, reward design and deployment bridges) narrows the gap between a policy that works in simulation and one that works on a real robot. This list collects open projects in each of these areas, grouped by the kind of robot and task they target, plus learning libraries, datasets, public leaderboards and the papers behind them.

Entries are ordered alphabetically within each section. Entries marked "(maintained by the list authors)" are disclosed in [Disclosure](#disclosure).

**Legend.** Notes in brackets at the end of an entry:

| Note | Meaning |
|---|---|
| *(maintained by the list authors)* | A Darg Labs project or list; see [Disclosure](#disclosure). |
| *(archived)* | The repository is read-only; it is kept as a reference work. |
| *non-commercial* | The code, weights or data may not be used commercially. Check the terms before use. |
| *status notes* | For example *alpha release* or *no longer actively developed*: the project's own description of its maintenance. |

## Contents

- [Physics engines and simulators](#physics-engines-and-simulators)
- [Robot learning platforms and environment suites](#robot-learning-platforms-and-environment-suites)
- [Manipulation benchmarks](#manipulation-benchmarks)
- [Navigation and household environments](#navigation-and-household-environments)
- [Locomotion, humanoids and whole-body control](#locomotion-humanoids-and-whole-body-control)
- [Aerial robots](#aerial-robots)
- [Reinforcement-learning libraries](#reinforcement-learning-libraries)
- [Imitation learning and robot policies](#imitation-learning-and-robot-policies)
- [Sim-to-real tools and robot models](#sim-to-real-tools-and-robot-models)
- [Datasets](#datasets)
- [Leaderboards and challenges](#leaderboards-and-challenges)
- [Papers](#papers)
- [Related lists](#related-lists)

## Physics engines and simulators

*Engines that step robot and object dynamics, from desktop simulators to GPU-parallel physics.*

- [Brax](https://github.com/google/brax) - JAX library for rigid-body physics simulation on accelerators, with training algorithms such as PPO and SAC that run on the same devices.
- [Bullet Physics SDK](https://github.com/bulletphysics/bullet3) - C++ library for collision detection and rigid- and soft-body dynamics, distributed with the PyBullet Python module used for robotics and reinforcement-learning simulation.
- [DART](https://github.com/dartsim/dart) - C++ library with Python bindings for kinematic and dynamic simulation of articulated rigid bodies in robotics and animation.
- [Drake](https://github.com/RobotLocomotion/drake) - C++ and Python toolbox for model-based robot design that combines multibody dynamics simulation, mathematical optimisation and control-system analysis.
- [Gazebo](https://github.com/gazebosim/gz-sim) - Robot simulator with pluggable physics and rendering engines, sensor models and ROS integration; the successor to Gazebo Classic.
- [Genesis](https://github.com/Genesis-Embodied-AI/genesis-world) - Python simulation platform for robotics and embodied AI that combines rigid-body, soft-body, fluid and other solvers with GPU-parallel execution and rendering.
- [Isaac Sim](https://github.com/isaac-sim/IsaacSim) - Robotics simulator built on NVIDIA Omniverse with GPU physics, sensor simulation and URDF and MJCF import for testing and training robots (source under Apache-2.0; some required components have separate NVIDIA terms).
- [MuJoCo](https://github.com/google-deepmind/mujoco) - General-purpose physics engine for articulated bodies with contact, with Python bindings and the JAX-based MJX backend for accelerator execution.
- [MuJoCo Warp](https://github.com/google-deepmind/mujoco_warp) - GPU implementation of MuJoCo written in NVIDIA Warp for running many simulations in parallel on NVIDIA hardware.
- [Newton](https://github.com/newton-physics/newton) - GPU physics engine built on NVIDIA Warp that brings several solvers, including MuJoCo Warp, under a common model, state and solver interface for robotics research.
- [Project Chrono](https://github.com/projectchrono/chrono) - C++ multiphysics library for multibody dynamics, vehicles, granular material and flexible bodies.
- [SAPIEN](https://github.com/haosulab/SAPIEN) - Simulator for articulated objects and robots with GPU-parallel physics and ray-traced rendering, used underneath ManiSkill.
- [ThreeDWorld](https://github.com/threedworld-mit/tdw) - Unity-based platform for interactive multi-modal physical simulation of agents and objects in 3D scenes (in long-term support with minor updates only).
- [Unity ML-Agents](https://github.com/Unity-Technologies/ml-agents) - Toolkit that turns Unity games and simulations into environments for training agents with reinforcement and imitation learning.
- [Warp](https://github.com/NVIDIA/warp) - Python framework that compiles kernels to CUDA or CPU code for differentiable, GPU-accelerated simulation.
- [Webots](https://github.com/cyberbotics/webots) - Desktop robot simulator with a library of robot models, sensors and controllers that can be written in several programming languages.

## Robot learning platforms and environment suites

*Frameworks and APIs that turn simulators into training and evaluation environments across many robots and tasks.*

- [dm_control](https://github.com/google-deepmind/dm_control) - MuJoCo-based Python stack from Google DeepMind with the Control Suite of continuous-control tasks and libraries for composing locomotion and manipulation environments.
- [Gymnasium](https://github.com/Farama-Foundation/Gymnasium) - Standard Python API for single-agent reinforcement-learning environments, with MuJoCo locomotion reference tasks; the maintained successor to OpenAI Gym.
- [Gymnasium-Robotics](https://github.com/Farama-Foundation/Gymnasium-Robotics) - MuJoCo robotics environments for Gymnasium, including Fetch arm and Shadow Hand tasks, Adroit, Franka Kitchen and maze navigation.
- [Isaac Lab](https://github.com/isaac-sim/IsaacLab) - Framework on Isaac Sim for GPU-parallel robot-learning environments, with reinforcement-learning, imitation-learning and motion-planning workflows for arms, legged robots and humanoids.
- [Isaac Lab-Arena](https://github.com/isaac-sim/IsaacLab-Arena) - Extension to Isaac Lab for composing tasks from reusable scenes, robots and objects and evaluating policies on them at scale (alpha release).
- [ManiSkill](https://github.com/mani-skill/ManiSkill) - GPU-parallel robot simulation framework and benchmark built on SAPIEN, covering manipulation, mobile manipulation and humanoid tasks with demonstration datasets.
- [mjlab](https://github.com/mujocolab/mjlab) - Robot-learning framework that pairs Isaac Lab's manager-based environment API with MuJoCo Warp for GPU simulation.
- [MuJoCo Playground](https://github.com/google-deepmind/mujoco_playground) - Suite of robot environments, reinforcement-learning tasks and hardware workflows from the MuJoCo team, covering locomotion and manipulation in simulation and on real robots.
- [RoboHive](https://github.com/vikashplus/robohive) - MuJoCo-based framework of robot-learning environments for arms, dexterous hands, quadrupeds and musculoskeletal models, with teleoperation and dataset tools.
- [RoboVerse](https://github.com/RoboVerseOrg/RoboVerse) - Evaluation framework for robot policies with one evaluator and result schema across MuJoCo and Isaac Sim, defined information-access tiers and a public leaderboard.
- [rus](https://github.com/darg-labs/rus) - Gymnasium environments in which a policy, either an RL agent or a language-model planner, chooses symbolic skills such as pick, place and navigate, and the reward comes from exact answer-set checks of subgoals and hard rules; part of a Rust robotics runtime (maintained by the list authors).
- [WareMax](https://github.com/darg-labs/waremax) - Deterministic warehouse simulator and reinforcement-learning benchmark in which a policy dispatches a fleet of mobile robots to pick tasks, with Gymnasium environments, heuristic baselines and an LLM-agent tool interface (maintained by the list authors).

## Manipulation benchmarks

*Fixed task sets, demonstrations and metrics for arm and hand manipulation.*

- [ARNOLD](https://github.com/arnold-benchmark/arnold) - Benchmark for language-grounded manipulation in Isaac Sim scenes, where tasks require reaching continuous object states such as a fill level or joint angle.
- [Bi-DexHands](https://github.com/PKU-MARL/DexterousHands) - Isaac Gym collection of bimanual dexterous-hand manipulation tasks with single- and multi-agent reinforcement-learning baselines.
- [BiGym](https://github.com/NeuracoreAI/bigym) - Benchmark of 40 mobile bimanual manipulation tasks in home scenes, with human-collected demonstrations for each task.
- [CALVIN](https://github.com/mees/calvin) - Benchmark for language-conditioned, long-horizon manipulation in which an agent completes chains of instructed tasks in simulated tabletop environments.
- [DexMimicGen](https://github.com/NVlabs/dexmimicgen) - Simulation environments and data-generation code that expand a few human demonstrations into large datasets for bimanual dexterous manipulation (NVIDIA non-commercial licence).
- [FurnitureBench](https://github.com/clvrai/furniture-bench) - Reproducible real-world benchmark for long-horizon furniture assembly, with a matching simulated environment and demonstration data.
- [gym-aloha](https://github.com/huggingface/gym-aloha) - Gymnasium environment of the ALOHA bimanual robot with insertion and cube-transfer tasks, used with LeRobot.
- [gym-pusht](https://github.com/huggingface/gym-pusht) - Gymnasium environment for the 2D Push-T task, used to benchmark imitation-learning policies.
- [LIBERO](https://github.com/Lifelong-Robot-Learning/LIBERO) - Benchmark for lifelong robot learning with procedurally generated manipulation task suites and human demonstrations, widely used to evaluate vision-language-action models.
- [Meta-World](https://github.com/Farama-Foundation/Metaworld) - MuJoCo benchmark of 50 robot-arm manipulation tasks for multi-task and meta reinforcement learning.
- [MimicGen](https://github.com/NVlabs/mimicgen) - Simulation environments and system for generating large manipulation datasets from a small number of human demonstrations (NVIDIA non-commercial licence).
- [panda-gym](https://github.com/qgallouedec/panda-gym) - PyBullet-based Gymnasium environments for the Franka Panda arm, including reach, push, slide, pick-and-place and stacking tasks.
- [RLBench](https://github.com/stepjam/RLBench) - Benchmark of 100 manipulation tasks in CoppeliaSim with motion-planned demonstrations for imitation and reinforcement learning (non-commercial academic licence).
- [RoboCasa](https://github.com/robocasa/robocasa) - Large-scale simulation of everyday kitchen tasks built on robosuite, with generated scenes and objects and demonstration datasets.
- [robosuite](https://github.com/ARISE-Initiative/robosuite) - Modular MuJoCo framework and benchmark for robot manipulation with configurable robots, grippers, controllers and tasks.
- [RoboTwin](https://github.com/RoboTwin-Platform/RoboTwin) - Dual-arm manipulation benchmark and data generator with domain-randomised scenes and many task variants.
- [SimplerEnv](https://github.com/simpler-env/SimplerEnv) - Simulated evaluation environments that mirror real-world setups, used to estimate the real-world performance of manipulation policies such as RT-1 and Octo.
- [VLABench](https://github.com/OpenMOSS/VLABench) - Benchmark of language-conditioned manipulation tasks with long-horizon reasoning, for evaluating vision-language-action models and embodied agents.

## Navigation and household environments

*Interactive indoor scenes for navigation, rearrangement and instruction following.*

- [AI2-THOR](https://github.com/allenai/ai2thor) - Unity-based interactive household environment with object states and physics, supporting navigation, arm-manipulation and real-world-counterpart (RoboTHOR) agents.
- [ALFRED](https://github.com/askforalfred/alfred) - Benchmark in AI2-THOR for mapping natural-language instructions and egocentric vision to sequences of household actions.
- [AllenAct](https://github.com/allenai/allenact) - PyTorch framework for embodied-AI research with support for AI2-THOR, Habitat and MiniGrid environments and baseline models.
- [BEHAVIOR-1K](https://github.com/StanfordVL/BEHAVIOR-1K) - Benchmark of 1,000 everyday household activities with the OmniGibson simulator, built on Isaac Sim, for mobile manipulation in realistic homes.
- [Embodied Agent Interface](https://github.com/embodied-agent-interface/embodied-agent-interface) - Benchmark that standardises goal specifications and module interfaces to evaluate language models on embodied decision-making in BEHAVIOR and VirtualHome.
- [Habitat-Lab](https://github.com/facebookresearch/habitat-lab) - Library for defining embodied-AI tasks such as navigation, rearrangement and human-robot collaboration and training agents on them in Habitat-Sim (no longer actively developed by Meta after v0.3.4).
- [Habitat-Sim](https://github.com/facebookresearch/habitat-sim) - 3D simulator for embodied AI that renders scanned and CAD indoor spaces with rigid-body physics and URDF robots (archived).
- [HomeRobot](https://github.com/facebookresearch/home-robot) - Mobile-manipulation research stack with simulated and real-robot environments for open-vocabulary pick-and-place in homes.
- [iGibson](https://github.com/StanfordVL/iGibson) - Bullet-based simulator of large interactive indoor scenes with object states such as temperature and cleanliness; the predecessor of OmniGibson.
- [InternUtopia](https://github.com/Sage-PhysicalAI/InternUtopia) - Isaac Sim-based platform for embodied-AI research with a large set of annotated interactive scenes and procedural indoor-scene generation, formerly named GRUtopia.
- [Matterport3D Simulator](https://github.com/peteanderson80/Matterport3DSimulator) - Simulator for moving through panoramic images of real buildings, used for the Room-to-Room vision-and-language navigation task.
- [PARTNR](https://github.com/facebookresearch/partnr-planner) - Benchmark in Habitat for planning and reasoning in human-robot collaboration tasks given in natural language, with LLM-based planner baselines.
- [ProcTHOR](https://github.com/allenai/procthor) - Procedural generator of interactive houses for AI2-THOR, used to train embodied agents on large numbers of varied scenes.
- [SPOC](https://github.com/allenai/spoc-robot-training) - Code and data for training transformer policies by imitating shortest-path planners in AI2-THOR houses and running them for real-world navigation and manipulation.
- [VLN-CE](https://github.com/jacobkrantz/VLN-CE) - Vision-and-language navigation in continuous environments, which moves the Room-to-Room task into Habitat with low-level actions.

## Locomotion, humanoids and whole-body control

*Environments and training code for legged robots, humanoids and simulated characters.*

- [ASAP](https://github.com/LeCAR-Lab/ASAP) - Code for aligning simulated and real physics by learning corrective actions from real-robot data, to transfer agile humanoid whole-body skills.
- [ASE](https://github.com/nv-tlabs/ASE) - Adversarial skill embeddings for training reusable controllers for physically simulated characters in Isaac Gym (NVIDIA non-commercial licence).
- [DeepMimic](https://github.com/xbpeng/DeepMimic) - Reinforcement-learning code for training simulated characters to imitate motion-capture clips while completing tasks.
- [HOVER](https://github.com/NVlabs/HOVER) - Isaac Lab code for training one neural whole-body controller for humanoids that supports several command modes.
- [HumanoidBench](https://github.com/carlosferrazza/humanoid-bench) - MuJoCo benchmark of locomotion and manipulation tasks for a simulated humanoid robot with dexterous hands.
- [HumanoidVerse](https://github.com/LeCAR-Lab/HumanoidVerse) - Framework for humanoid sim-to-real learning that separates simulators, tasks and algorithms so that each can be swapped.
- [legged_gym](https://github.com/leggedrobotics/legged_gym) - Isaac Gym environments for training legged robots on rough terrain, with the randomisation used for sim-to-real transfer (environments since migrated to Isaac Lab).
- [LocoMuJoCo](https://github.com/robfiras/loco-mujoco) - Imitation-learning benchmark for locomotion with humanoid and quadruped models in MuJoCo and retargeted motion-capture datasets.
- [MimicKit](https://github.com/xbpeng/MimicKit) - Suite of motion-imitation methods, including DeepMimic and AMP, for training controllers of simulated characters and robots.
- [MuJoCo MPC](https://github.com/google-deepmind/mujoco_mpc) - Interactive tool for real-time predictive control with MuJoCo, used to synthesise behaviour for locomotion and manipulation tasks.
- [MyoSuite](https://github.com/MyoHub/myosuite) - Environments in which musculoskeletal models of human limbs, simulated with MuJoCo, solve motor-control and manipulation tasks.
- [Perpetual Humanoid Control](https://github.com/ZhengyiLuo/PHC) - Physics-based humanoid controller for real-time motion imitation and recovery from falls, trained in Isaac Gym.
- [ProtoMotions](https://github.com/NVlabs/ProtoMotions) - GPU-accelerated framework for training physically simulated humanoids and characters with motion imitation and reinforcement learning across several simulators.
- [Robot Parkour Learning](https://github.com/ZiwenZhuang/parkour) - Isaac Gym code for learning vision-based parkour skills on quadrupeds and distilling them into a single policy.
- [Robotic World Model](https://github.com/leggedrobotics/robotic_world_model) - Model-based reinforcement learning for legged locomotion in Isaac Lab, in which policies are optimised on rollouts imagined by a learned dynamics model.
- [unitree_rl_gym](https://github.com/unitreerobotics/unitree_rl_gym) - Reinforcement-learning training for Unitree quadruped and humanoid robots in Isaac Gym, with MuJoCo sim-to-sim checks and real-robot deployment.
- [Walk These Ways](https://github.com/Improbable-AI/walk-these-ways) - Sim-to-real reinforcement-learning training and deployment tools for the Unitree Go1 quadruped.

## Aerial robots

*Simulators and environments for learning to fly multirotors.*

- [Aerial Gym Simulator](https://github.com/ntnu-arl/aerial_gym_simulator) - Isaac Gym-based simulator for training control and navigation policies for multirotor aerial robots in parallel.
- [AirSim](https://github.com/microsoft/AirSim) - Unreal Engine simulator for drones and cars with APIs for perception, control and reinforcement-learning research.
- [Flightmare](https://github.com/uzh-rpg/flightmare) - Quadrotor simulator that pairs a fast dynamics model with a Unity renderer for reinforcement learning and vision-based flight.
- [gym-pybullet-drones](https://github.com/learnsyslab/gym-pybullet-drones) - PyBullet Gymnasium environments for single- and multi-agent reinforcement learning of quadcopter control.

## Reinforcement-learning libraries

*Algorithm implementations that plug into the environments above.*

- [CleanRL](https://github.com/vwxyzjn/cleanrl) - Single-file implementations of deep reinforcement-learning algorithms, including PPO variants for Isaac Gym and EnvPool.
- [DreamerV3](https://github.com/danijar/dreamerv3) - Model-based reinforcement-learning agent that learns a world model and trains behaviour on imagined trajectories.
- [HIL-SERL](https://github.com/rail-berkeley/hil-serl) - Human-in-the-loop extension of SERL that combines demonstrations and online human corrections for reinforcement learning on real robots.
- [rl_games](https://github.com/Denys88/rl_games) - Reinforcement-learning library with GPU-oriented PPO and SAC implementations, used as a training backend in Isaac Gym and Isaac Lab examples.
- [RSL-RL](https://github.com/leggedrobotics/rsl_rl) - Compact PyTorch implementations of PPO and related algorithms for robotics, used as a training backend for Isaac Lab locomotion tasks.
- [SERL](https://github.com/rail-berkeley/serl) - Software suite for sample-efficient reinforcement learning on real robots, with controllers, reward classifiers and off-policy learners.
- [skrl](https://github.com/Toni-SM/skrl) - Modular reinforcement-learning library in PyTorch, JAX and Warp with support for Gymnasium, Isaac Lab and other vectorised environments.
- [Stable-Baselines3](https://github.com/DLR-RM/stable-baselines3) - PyTorch implementations of reinforcement-learning algorithms such as PPO, SAC and TD3 behind a common interface.
- [TD-MPC2](https://github.com/nicklashansen/tdmpc2) - Model-based reinforcement-learning algorithm that plans in a learned latent space, evaluated on continuous-control tasks from DMControl, Meta-World and ManiSkill.
- [TorchRL](https://github.com/pytorch/rl) - PyTorch library of modular reinforcement-learning components, including environment wrappers, replay buffers, losses and data collectors.

## Imitation learning and robot policies

*Code and models for learning robot policies from demonstrations.*

- [3D Diffusion Policy](https://github.com/YanjieZe/3D-Diffusion-Policy) - Visuomotor imitation learning that conditions diffusion policies on compact 3D point-cloud representations.
- [act-plus-plus](https://github.com/MarkFzp/act-plus-plus) - Imitation-learning code for Action Chunking with Transformers, Diffusion Policy and VINN, including the co-training used for Mobile ALOHA.
- [Diffusion Policy](https://github.com/real-stanford/diffusion_policy) - Visuomotor policy learning that represents robot actions with a conditional denoising diffusion process, with simulated benchmarks and real-robot code.
- [Isaac GR00T](https://github.com/NVIDIA/Isaac-GR00T) - Open foundation model and fine-tuning code for generalist humanoid robot policies.
- [LeRobot](https://github.com/huggingface/lerobot) - PyTorch library with datasets, pretrained policies, simulation environments and hardware drivers for end-to-end robot learning.
- [Octo](https://github.com/octo-models/octo) - Transformer-based generalist robot policy trained on Open X-Embodiment data, with code for fine-tuning to new robots.
- [openpi](https://github.com/Physical-Intelligence/openpi) - Open weights and training code for the π0 family of vision-language-action models.
- [OpenVLA](https://github.com/openvla/openvla) - Vision-language-action model and training code for robot manipulation, trained on Open X-Embodiment data.
- [robomimic](https://github.com/ARISE-Initiative/robomimic) - Framework for robot learning from demonstrations with offline-learning algorithms, standardised datasets and robosuite-based benchmarks.

## Sim-to-real tools and robot models

*Kinematics, robot descriptions, reward design and deployment tools that help a simulated policy run on a real robot.*

- [cuRobo](https://github.com/NVlabs/curobo) - CUDA-accelerated library for robot kinematics, collision checking, inverse kinematics and motion generation.
- [DrEureka](https://github.com/eureka-research/DrEureka) - Uses large language models to design reward functions and domain-randomisation settings for sim-to-real transfer.
- [Eureka](https://github.com/eureka-research/Eureka) - Uses coding large language models to write and refine reward functions for reinforcement learning in Isaac Gym.
- [Isaac Lab Eureka](https://github.com/NVlabs/IsaacLabEureka) - Implementation of Eureka's LLM-based reward design for Isaac Lab tasks.
- [mink](https://github.com/kevinzakka/mink) - Python library for differential inverse kinematics based on MuJoCo.
- [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie) - Collection of curated MuJoCo models of robot arms, hands, quadrupeds and humanoids (each model has its own licence).
- [Phobos](https://github.com/dfki-ric/phobos) - Blender add-on for creating and editing URDF, SDF and SMURF robot models.
- [Pinocchio](https://github.com/stack-of-tasks/pinocchio) - C++ and Python library of rigid-body dynamics algorithms and their analytical derivatives.
- [rl_sar](https://github.com/fan-ziqi/rl_sar) - Framework for simulation checks and real-robot deployment of reinforcement-learning policies for quadruped, wheeled and humanoid robots.
- [robot_descriptions.py](https://github.com/robot-descriptions/robot_descriptions.py) - Python package for loading over 200 robot descriptions in URDF and MJCF formats into common robotics frameworks.
- [unitree_mujoco](https://github.com/unitreerobotics/unitree_mujoco) - MuJoCo simulator for Unitree robots that runs the same SDK and ROS 2 control programs as the real hardware.
- [Universal Manipulation Interface](https://github.com/real-stanford/universal_manipulation_interface) - Hand-held gripper data-collection system and policy-learning framework for transferring human demonstrations to robot arms.

## Datasets

*Demonstration and offline reinforcement-learning datasets.*

- [BridgeData V2](https://rail-berkeley.github.io/bridgedata/) - Dataset of robot-arm manipulation demonstrations across many environments and tasks, for training policies conditioned on goal images or language.
- [D4RL](https://github.com/Farama-Foundation/D4RL) - Reference environments and datasets for offline reinforcement learning, being migrated to Gymnasium, Gymnasium-Robotics and Minari.
- [DROID](https://droid-dataset.github.io/) - In-the-wild dataset of teleoperated robot-arm manipulation collected across many buildings and scenes, with policy-learning code.
- [LeRobot on Hugging Face](https://huggingface.co/lerobot) - Hugging Face organisation that hosts robot demonstration datasets and pretrained policies in the LeRobot format.
- [Minari](https://github.com/Farama-Foundation/Minari) - Standard format and tooling for offline reinforcement-learning datasets, with reference datasets for Gymnasium environments.
- [MoCapAct](https://github.com/microsoft/MoCapAct) - Dataset of expert policies and rollouts that track motion-capture clips with the dm_control CMU humanoid.
- [Open X-Embodiment](https://github.com/google-deepmind/open_x_embodiment) - Pooled dataset of robot demonstrations from many institutions and robot types in a common format, with RT-X model checkpoints.

## Leaderboards and challenges

*Public competitions and rankings with fixed evaluation rules.*

- [BEHAVIOR Challenge](https://behavior.stanford.edu/challenge/) - Challenge on household activities in BEHAVIOR-1K, with a public leaderboard, baselines and evaluation rules.
- [CALVIN leaderboard](http://calvin.cs.uni-freiburg.de/) - Project page with a leaderboard of results on CALVIN's long-horizon, language-conditioned manipulation chains.
- [Embodied AI Workshop](https://embodied-ai.org/) - Annual CVPR workshop that collects embodied-AI challenges in navigation, manipulation and rearrangement.
- [Habitat Navigation Challenge 2023](https://aihabitat.org/challenge/2023/) - ObjectNav and ImageNav challenges in Habitat, evaluated on held-out scenes.
- [RoboArena](https://robo-arena.github.io/) - Distributed real-world evaluation of generalist robot policies, ranked from double-blind pairwise comparisons on DROID robots at several institutions.

## Papers

*Papers behind the main methods, tools and benchmarks on this list.*

- [BEHAVIOR-1K: A Human-Centered, Embodied AI Benchmark with 1,000 Everyday Activities and Realistic Simulation](https://arxiv.org/abs/2403.09227) - Paper introducing the BEHAVIOR-1K activities and the OmniGibson simulator.
- [Brax - A Differentiable Physics Engine for Large Scale Rigid Body Simulation](https://arxiv.org/abs/2106.13281) - Paper describing the Brax JAX physics engine and its accelerator-based training pipelines.
- [CALVIN: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks](https://arxiv.org/abs/2112.03227) - Tests whether a robot can follow a sequence of language instructions across different tabletop environments.
- [dm_control: Software and Tasks for Continuous Control](https://arxiv.org/abs/2006.12983) - Paper describing the dm_control software stack and the Control Suite tasks.
- [Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World](https://arxiv.org/abs/1703.06907) - Paper showing that randomising simulated visual appearance lets detectors trained only in simulation work on a real robot.
- [Evaluating Real-World Robot Manipulation Policies in Simulation](https://arxiv.org/abs/2405.05941) - Paper behind SimplerEnv on building simulated evaluations whose results track real-world policy performance.
- [Habitat: A Platform for Embodied AI Research](https://arxiv.org/abs/1904.01201) - Paper introducing the Habitat simulator and library for embodied navigation research.
- [Isaac Gym: High Performance GPU-Based Physics Simulation For Robot Learning](https://arxiv.org/abs/2108.10470) - Paper describing end-to-end GPU simulation and training for robot reinforcement learning.
- [Learning Dexterous In-Hand Manipulation](https://arxiv.org/abs/1808.00177) - Paper on training a dexterous-hand policy entirely in randomised simulation and transferring it to a physical hand.
- [Learning to Walk in Minutes Using Massively Parallel Deep Reinforcement Learning](https://arxiv.org/abs/2109.11978) - Paper behind legged_gym on training quadruped locomotion with thousands of parallel simulated robots.
- [LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning](https://arxiv.org/abs/2306.03310) - Paper introducing the LIBERO task suites for lifelong robot learning.
- [ManiSkill3: GPU Parallelized Robotics Simulation and Rendering for Generalizable Embodied AI](https://arxiv.org/abs/2410.00425) - Paper describing GPU-parallel simulation and rendering in ManiSkill3.
- [MuJoCo Playground](https://arxiv.org/abs/2502.08844) - Paper describing the MuJoCo Playground environments and their sim-to-real results.
- [Open X-Embodiment: Robotic Learning Datasets and RT-X Models](https://arxiv.org/abs/2310.08864) - Paper introducing the pooled Open X-Embodiment dataset and cross-robot RT-X models.
- [Orbit: A Unified Simulation Framework for Interactive Robot Learning Environments](https://arxiv.org/abs/2301.04195) - Paper describing Orbit, the framework that became Isaac Lab.
- [What Matters in Learning from Offline Human Demonstrations for Robot Manipulation](https://arxiv.org/abs/2108.03298) - Study behind robomimic of which algorithm and data choices matter when learning manipulation from demonstrations.

## Related lists

*Other curated lists that overlap with this one.*

- [Awesome Embodied Robotics and Agent](https://github.com/zchoi/Awesome-Embodied-Robotics-and-Agent) - Research on embodied AI and robots that use large language models.
- [Awesome Embodied Vision](https://github.com/ChanganVR/awesome-embodied-vision) - Reading list for embodied vision, navigation and interaction research.
- [Awesome Embodied VLA/VA/VLN](https://github.com/jonyzhang2023/awesome-embodied-vla-va-vln) - Research on vision-language-action models, vision-language navigation and related embodied AI.
- [Awesome Humanoid Robot Learning](https://github.com/YanjieZe/awesome-humanoid-robot-learning) - Papers on humanoid robot learning.
- [Awesome LLM Robotics](https://github.com/GT-RIPL/Awesome-LLM-Robotics) - Papers and code that use large language and multimodal models for robotics and reinforcement learning.
- [Awesome Reinforcement Learning](https://github.com/aikorea/awesome-rl) - Reinforcement-learning code, tutorials and papers.
- [Awesome Robot Descriptions](https://github.com/robot-descriptions/awesome-robot-descriptions) - Robot descriptions in URDF and MJCF formats.
- [Awesome Robotics Libraries](https://github.com/jslee02/awesome-robotics-libraries) - Robotics libraries and software, including simulators and dynamics engines.
- [Awesome Warehouse Simulation](https://github.com/darg-labs/awesome-warehouse-simulation) - Warehouse and fulfilment simulators, reinforcement-learning environments, multi-robot path finding and related benchmarks (maintained by the list authors).
- [Embodied AI Paper List](https://github.com/HCPLab-SYSU/Embodied_AI_Paper_List) - Papers and resources that accompany a survey of embodied AI.

## Disclosure

Darg Labs maintains this list and the six other lists in its physical-AI corpus, linked at the top. Entries marked "(maintained by the list authors)" are Darg Labs work: [rus](https://github.com/darg-labs/rus) and [WareMax](https://github.com/darg-labs/waremax), under Robot learning platforms and environment suites, and the sibling list Awesome Warehouse Simulation, under Related lists. They are held to the same inclusion criteria as every other entry and are not given priority in ordering.

## Contributing

Contributions are welcome. Please read the [contribution guidelines](CONTRIBUTING.md) first. To suggest an entry without a pull request, use the [New entry form](https://github.com/darg-labs/awesome-robot-learning-environments/issues/new?template=new-entry.yml). Review and curation tasks that need no code are labelled [good first issue](https://github.com/darg-labs/awesome-robot-learning-environments/issues?q=is%3Aopen+label%3A%22good+first+issue%22) and are on the [Darg Labs roadmap](https://github.com/orgs/darg-labs/projects/1). Questions and ideas are welcome in [Darg Labs Discussions](https://github.com/orgs/darg-labs/discussions), where the [track threads](https://github.com/orgs/darg-labs/discussions/9) group contributor paths by topic.

## License

[![CC0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/cc-zero.svg)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the contributors have waived all copyright and related rights to this list under [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/). Linked projects keep their own licences.

---

<sub>A Darg Labs list · Scotland, UK · <a href="https://github.com/darg-labs">github.com/darg-labs</a> · part of the Darg Labs physical-AI corpus</sub>
