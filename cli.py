import click
from utils import *

@click.group()
def cli():
    """SIR server management"""
    pass

@cli.group()
def domain():
    """Manage domains"""
    pass

@domain.command()
@click.argument('name', type=str, required=True)
@click.argument('ip', type=str, required=True)
@click.argument('owner', type=str, required=True)
def add(name:str, ip:str, owner: str):
    """Add a domain"""
    add_domain(name,ip,owner)

@domain.command()
@click.argument('name', type=str, required=True)
def remove(name:str):
    """Remove a domain"""
    remove_domain(name)

@domain.command()
def list():
    """List all domains"""
    l = domain_list()
    for i in l:
        print(f"DN: {i[0]} Owner: {i[1]} IP: {i[2]}")

@cli.group()
def server():
    """Manage other SIR servers"""
    pass

@server.command()
@click.argument('name', type=str, required=True)
@click.argument('ip', type=str, required=True)
def add(name:str, ip:str):
    """Add a SIR server"""
    add_server(name,ip)

@server.command()
@click.argument('name', type=str, required=True)
def remove(name:str):
    """Remove a SIR server"""
    remove_server(name)

@server.command()
def list():
    l = server_list()
    for i in l:
        print(f"DS: {i[0]} IP: {i[1]}")

if __name__ == '__main__':
    cli()
