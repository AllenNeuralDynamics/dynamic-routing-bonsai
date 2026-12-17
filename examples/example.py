import datetime
import os

from aind_behavior_services.session import Session
import aind_behavior_services.rig.cameras as cameras
import aind_behavior_services.rig.harp as harp
import aind_behavior_services.task.distributions as distributions

from aind_behavior_dynamic_routing_bonsai.rig import AindBehaviorDynamicRoutingBonsaiRig
from aind_behavior_dynamic_routing_bonsai.task_logic import (
    AindBehaviorDynamicRoutingBonsaiTaskLogic,
    AindBehaviorDynamicRoutingBonsaiTaskParameters,
)


def mock_session() -> Session:
    """Generate a mock Session model."""
    return Session(
        date=datetime.datetime.now(tz=datetime.timezone.utc),
        experiment="AindBehaviorDynamicRoutingBonsai",
        subject="test",
        notes="test session",
        allow_dirty_repo=True,
        skip_hardware_validation=False,
        experimenter=["Foo", "Bar"],
    )


def mock_rig() -> AindBehaviorDynamicRoutingBonsaiRig:
    """Generate a mock rig model. Add the project's devices as the rig grows."""
    return AindBehaviorDynamicRoutingBonsaiRig(
        rig_name="test_rig",
        computer_name="test_computer",
        data_directory="C:/data",
        harp_behavior=harp.HarpBehavior(port_name="COM3"),
        harp_sound_card=harp.HarpSoundCard(port_name="COM4"),
        harp_lickety_split=harp.HarpLicketySplit(port_name="COM5"),
        camera_controller=cameras.CameraController(
            cameras={}
        )
    )


def mock_task_logic() -> AindBehaviorDynamicRoutingBonsaiTaskLogic:
    """Generate a mock task-logic model. Fill in the task parameters as they are defined."""
    return AindBehaviorDynamicRoutingBonsaiTaskLogic(
        task_parameters=AindBehaviorDynamicRoutingBonsaiTaskParameters(
            rng_seed=0,
            task_blocks=[],
            pre_stimulus_time_distribution=distributions.ExponentialDistribution()
        ),
    )


def main(path_seed: str = "./local/{schema}.json"):
    models = [mock_task_logic(), mock_session(), mock_rig()]
    os.makedirs(os.path.dirname(path_seed), exist_ok=True)
    for model in models:
        with open(path_seed.format(schema=model.__class__.__name__), "w", encoding="utf-8") as f:
            f.write(model.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
