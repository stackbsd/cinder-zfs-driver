"""Tests for reverting a volume to a snapshot."""

import types
import unittest

from oslo_config import cfg

from tests.test_locality import make_driver

CONF = cfg.CONF


class TestRevertToSnapshot(unittest.TestCase):
    """revert_to_snapshot rolls the zvol back past newer snapshots."""

    def test_rollback_is_recursive(self):
        """The rollback passes -r to zfs."""
        CONF.set_override(
            'zfs_dataset', 'zroot/cinder', group='backend_defaults'
        )
        self.addCleanup(
            CONF.clear_override, 'zfs_dataset', group='backend_defaults'
        )
        drv = make_driver()
        snapshot = types.SimpleNamespace(
            volume_name='volume-abc', name='snapshot-def'
        )
        drv.revert_to_snapshot(None, None, snapshot)
        drv._execute.assert_called_once_with(
            'zfs', 'rollback', '-r', 'zroot/cinder/volume-abc@snapshot-def'
        )
