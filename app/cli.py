
import click

@click.command('seed-blocks')
def seed_blocks():
    """Seed the database with block categories and definitions"""
    from app import db
    from app.models import BlockCategory, BlockDefinition, WorkflowTemplate
    from app.block_generator import DEFAULT_BLOCKS
    
    click.echo('Seeding block system...')
    
    # Create block categories
    categories = {
        'Actions': {'color': '#28a745', 'icon': 'fas fa-play', 'sort_order': 1},
        'Logic': {'color': '#ffc107', 'icon': 'fas fa-code-branch', 'sort_order': 2},
        'Variables': {'color': '#17a2b8', 'icon': 'fas fa-tag', 'sort_order': 3},
        'Math': {'color': '#dc3545', 'icon': 'fas fa-calculator', 'sort_order': 4}
    }
    
    category_objects = {}
    for name, props in categories.items():
        category = BlockCategory.query.filter_by(name=name).first()
        if not category:
            category = BlockCategory(
                name=name,
                description=f'Blocks for {name.lower()} operations',
                color=props['color'],
                icon=props['icon'],
                sort_order=props['sort_order']
            )
            db.session.add(category)
            db.session.flush()  # Get the ID
        category_objects[name] = category
    
    # Create block definitions
    for block_data in DEFAULT_BLOCKS:
        category = category_objects.get(block_data['category'])
        if not category:
            continue
            
        existing = BlockDefinition.query.filter_by(
            name=block_data['name'],
            category_id=category.id
        ).first()
        
        if not existing:
            block = BlockDefinition(
                name=block_data['name'],
                description=block_data['description'],
                category_id=category.id,
                block_type=block_data['type'],
                parameters=block_data['parameters'],
                python_code='',  # Will be generated dynamically
                sort_order=len(category.blocks.all()) + 1
            )
            db.session.add(block)
    
    # Create workflow templates
    templates = [
        {
            'name': 'Simple Greeting',
            'description': 'Send a simple greeting message',
            'category': 'beginner',
            'workflow_data': {
                'blocks': {
                    'block_1': {
                        'type': 'send_message',
                        'name': 'Send Message',
                        'parameters': {'message': 'Hello! Welcome to our bot!'}
                    }
                },
                'connections': []
            }
        },
        {
            'name': 'Random Number Generator',
            'description': 'Generate and display a random number',
            'category': 'beginner',
            'workflow_data': {
                'blocks': {
                    'block_1': {
                        'type': 'random',
                        'name': 'Random Number',
                        'parameters': {
                            'min': 1,
                            'max': 100,
                            'result_variable': 'random_num'
                        }
                    },
                    'block_2': {
                        'type': 'send_message',
                        'name': 'Send Message',
                        'parameters': {'message': 'Your random number is: {random_num}'}
                    }
                },
                'connections': [
                    {'source': 'block_1', 'target': 'block_2'}
                ]
            }
        },
        {
            'name': 'Conditional Response',
            'description': 'Send different messages based on a condition',
            'category': 'intermediate',
            'workflow_data': {
                'blocks': {
                    'block_1': {
                        'type': 'variable',
                        'name': 'Variable',
                        'parameters': {
                            'variable_name': 'hour',
                            'value': '12'
                        }
                    },
                    'block_2': {
                        'type': 'if_condition',
                        'name': 'If Condition',
                        'parameters': {'condition': 'hour < 12'}
                    },
                    'block_3': {
                        'type': 'send_message',
                        'name': 'Send Message',
                        'parameters': {'message': 'Good morning!'}
                    },
                    'block_4': {
                        'type': 'send_message',
                        'name': 'Send Message',
                        'parameters': {'message': 'Good afternoon!'}
                    }
                },
                'connections': [
                    {'source': 'block_1', 'target': 'block_2'},
                    {'source': 'block_2', 'target': 'block_3'},
                    {'source': 'block_2', 'target': 'block_4'}
                ]
            }
        }
    ]
    
    for template_data in templates:
        existing = WorkflowTemplate.query.filter_by(name=template_data['name']).first()
        if not existing:
            template = WorkflowTemplate(
                name=template_data['name'],
                description=template_data['description'],
                category=template_data['category'],
                workflow_data=template_data['workflow_data']
            )
            db.session.add(template)
    
    try:
        db.session.commit()
        click.echo('✅ Block system seeded successfully!')
        click.echo(f'Created {len(categories)} categories')
        click.echo(f'Created {len(DEFAULT_BLOCKS)} block definitions')
        click.echo(f'Created {len(templates)} workflow templates')
    except Exception as e:
        db.session.rollback()
        click.echo(f'❌ Error seeding blocks: {e}')


def register_commands(app):
    """Register CLI commands with the Flask app"""
    app.cli.add_command(seed_blocks)