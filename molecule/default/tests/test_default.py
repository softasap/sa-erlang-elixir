import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_erlang_installed(host):
    assert host.package('erlang').is_installed


def test_erlang_binary(host):
    erl = host.run('erl -noshell -eval "halt()."')
    assert erl.rc == 0


def test_elixir_installed(host):
    assert host.package('elixir').is_installed


def test_elixir_binary(host):
    elixir = host.run('elixir --version')
    assert elixir.rc == 0
    assert 'Elixir' in elixir.stdout
