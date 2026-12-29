"""Tests for loop detection configuration."""

import pytest

from deerflow.config.loop_detection_config import LoopDetectionConfig


class TestLoopDetectionConfig:
    def test_defaults_match_middleware_defaults(self):
        config = LoopDetectionConfig()

        assert config.enabled is True
        assert config.warn_threshold == 3
        assert config.hard_limit == 5
        assert config.window_size == 20
        assert config.max_tracked_threads == 100
        assert config.tool_freq_warn == 30
        assert config.tool_freq_hard_limit == 50

    def test_stagnation_stops_are_opt_in(self):
        """[argus patch #68] Upstream turns this layer on by default; a fork stack asks for it."""
        assert LoopDetectionConfig().stagnation_detection_enabled is False
        assert LoopDetectionConfig(stagnation_detection_enabled=True).stagnation_detection_enabled is True

    def test_accepts_custom_values(self):
        config = LoopDetectionConfig(
            enabled=False,
            warn_threshold=10,
            hard_limit=20,
            window_size=50,
            max_tracked_threads=200,
            tool_freq_warn=60,
            tool_freq_hard_limit=80,
        )

        assert config.enabled is False
        assert config.warn_threshold == 10
        assert config.hard_limit == 20
        assert config.window_size == 50
        assert config.max_tracked_threads == 200
        assert config.tool_freq_warn == 60
        assert config.tool_freq_hard_limit == 80

    def test_accepts_numeric_string_thresholds(self):
        config = LoopDetectionConfig.model_validate(
            {
                "warn_threshold": "10",
                "hard_limit": "20",
                "window_size": "50",
                "max_tracked_threads": "200",
                "tool_freq_warn": "60",
                "tool_freq_hard_limit": "80",
                "tool_freq_overrides": {"bash": {"warn": "150", "hard_limit": "300"}},
            },
        )

        assert config.warn_threshold == 10
        assert config.hard_limit == 20
        assert config.window_size == 50
        assert config.max_tracked_threads == 200
        assert config.tool_freq_warn == 60
        assert config.tool_freq_hard_limit == 80
        assert config.tool_freq_overrides["bash"].warn == 150
        assert config.tool_freq_overrides["bash"].hard_limit == 300

    def test_rejects_zero_thresholds(self):
        with pytest.raises(ValueError):
            LoopDetectionConfig(warn_threshold=0)

        with pytest.raises(ValueError):
            LoopDetectionConfig(hard_limit=0)

        with pytest.raises(ValueError):
            LoopDetectionConfig(tool_freq_warn=0)

        with pytest.raises(ValueError):
            LoopDetectionConfig(tool_freq_hard_limit=0)

    @pytest.mark.parametrize(
        ("payload", "field"),
        [
            ({"warn_threshold": True}, "warn_threshold"),
            ({"warn_threshold": 1, "hard_limit": True}, "hard_limit"),
            ({"window_size": True}, "window_size"),
            ({"max_tracked_threads": True}, "max_tracked_threads"),
            ({"tool_freq_warn": True}, "tool_freq_warn"),
            ({"tool_freq_warn": 1, "tool_freq_hard_limit": True}, "tool_freq_hard_limit"),
            ({"tool_freq_overrides": {"bash": {"warn": True, "hard_limit": 2}}}, "warn"),
            ({"tool_freq_overrides": {"bash": {"warn": 1, "hard_limit": True}}}, "hard_limit"),
        ],
    )
    def test_rejects_boolean_integer_thresholds(self, payload, field):
        with pytest.raises(ValueError, match=field):
            LoopDetectionConfig(**payload)

    def test_rejects_hard_limit_below_warn_threshold(self):
        with pytest.raises(ValueError, match="hard_limit"):
            LoopDetectionConfig(warn_threshold=5, hard_limit=4)

    def test_rejects_tool_freq_hard_limit_below_warn_threshold(self):
        with pytest.raises(ValueError, match="tool_freq_hard_limit"):
            LoopDetectionConfig(tool_freq_warn=5, tool_freq_hard_limit=4)

    def test_tool_freq_override_valid(self):
        config = LoopDetectionConfig(tool_freq_overrides={"bash": {"warn": 150, "hard_limit": 300}})
        override = config.tool_freq_overrides["bash"]
        assert override.warn == 150
        assert override.hard_limit == 300

    def test_tool_freq_override_subcategory_valid(self):
        """[argus patch #82] Subcategory keys such as bash.inspection validate and carry through."""
        config = LoopDetectionConfig(tool_freq_overrides={"bash.inspection": {"warn": 25, "hard_limit": 50}})
        override = config.tool_freq_overrides["bash.inspection"]
        assert override.warn == 25
        assert override.hard_limit == 50

    def test_tool_freq_override_rejects_zero_warn(self):
        with pytest.raises(ValueError):
            LoopDetectionConfig(tool_freq_overrides={"bash": {"warn": 0, "hard_limit": 10}})

    def test_tool_freq_override_rejects_hard_limit_below_warn(self):
        with pytest.raises(ValueError, match="hard_limit"):
            LoopDetectionConfig(tool_freq_overrides={"bash": {"warn": 100, "hard_limit": 50}})

    def test_read_file_bucket_size_defaults_to_upstream_200(self):
        """[argus] Field defaults to the upstream 200 so it is purely additive."""
        assert LoopDetectionConfig().read_file_bucket_size_lines == 200

    def test_read_file_bucket_size_accepts_custom_value(self):
        assert LoopDetectionConfig(read_file_bucket_size_lines=50).read_file_bucket_size_lines == 50

    def test_read_file_bucket_size_rejects_zero(self):
        with pytest.raises(ValueError):
            LoopDetectionConfig(read_file_bucket_size_lines=0)

    def test_no_hard_stop_tools_defaults_to_empty(self):
        """[argus] Patch #68: empty default keeps upstream behavior unless a
        deployment explicitly opts tools out of hard stops."""
        assert LoopDetectionConfig().no_hard_stop_tools == []

    def test_no_hard_stop_tools_accepts_tool_names(self):
        config = LoopDetectionConfig(no_hard_stop_tools=["code_search_logs", "web_search"])
        assert config.no_hard_stop_tools == ["code_search_logs", "web_search"]

    def test_recoverable_retry_limit_defaults_to_24(self):
        """[argus] Patch #68: 3x a typical hard_limit (8) of downgraded identical
        retries before the loop detector stops coddling and hard-stops anyway."""
        assert LoopDetectionConfig().recoverable_retry_limit == 24

    def test_recoverable_retry_limit_accepts_custom_value(self):
        assert LoopDetectionConfig(recoverable_retry_limit=40).recoverable_retry_limit == 40

    def test_recoverable_retry_limit_rejects_zero(self):
        with pytest.raises(ValueError):
            LoopDetectionConfig(recoverable_retry_limit=0)
