#!/usr/bin/env python

# Copyright 2025 The HuggingFace Inc. team. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from dataclasses import dataclass

from ..config import TeleoperatorConfig


@dataclass
class SevenDofLeaderConfigBase:
    """Base configuration for eight-motor Feetech leader (joint_1..joint_7 + gripper)."""

    port: str

    use_degrees: bool = False

    # Joint that can rotate 360°; range fixed 0~4095 during calibration.
    full_turn_motor: str = "joint_6"


@TeleoperatorConfig.register_subclass("seven_dof_leader")
@dataclass
class SevenDofLeaderConfig(TeleoperatorConfig, SevenDofLeaderConfigBase):
    pass
