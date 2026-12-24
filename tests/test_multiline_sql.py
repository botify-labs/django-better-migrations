from unittest import mock

from django.db import migrations
from django.db.migrations.writer import MigrationWriter


@mock.patch("django_better_migrations.migration_writer_patch.MigrationExecutor")
def test_sql_on_several_lines_is_commented_out(executor, tmp_path):
    executor.return_value.loader.collect_sql.return_value = ["SELECT 1,\n2,\r3;", "SELECT 4;"]
    with mock.patch.object(MigrationWriter, "path", tmp_path / "0001_sql.py"):
        content = MigrationWriter(migrations.Migration("0001_sql", "example_app")).as_string()
    compile(content, "0001_sql.py", "exec")
    assert "# SELECT 1,\n# 2,\n# 3;\n# SELECT 4;\n" in content
