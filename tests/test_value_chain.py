import pytest

from aiimpact.value_chain import ACTIVITIES, ActivityType, activities_by_type, get_activity


def test_porter_has_five_primary_and_four_support_activities():
    assert len(activities_by_type(ActivityType.PRIMARY)) == 5
    assert len(activities_by_type(ActivityType.SUPPORT)) == 4


def test_keys_are_unique():
    keys = [a.key for a in ACTIVITIES]
    assert len(keys) == len(set(keys))


def test_get_activity():
    assert get_activity("procurement").type is ActivityType.SUPPORT
    with pytest.raises(KeyError):
        get_activity("does_not_exist")
