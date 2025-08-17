"""
Block Registry - Single source of truth for all block definitions
"""

from typing import Dict, Any, List, Optional, Callable
from dataclasses import dataclass
from enum import Enum
import uuid

class BlockCategory(Enum):
    VARIABLES = "variables"
    TEXT = "text"
    MATH = "math"
    ACTIONS = "actions"
    LOGIC = "logic"

class InputType(Enum):
    STRING = "string"
    NUMBER = "number"
    BOOLEAN = "boolean"
    ANY = "any"

@dataclass
class BlockInput:
    name: str
    type: InputType
    required: bool = True
    default: Any = None
    placeholder: str = ""

@dataclass
class BlockOutput:
    name: str
    type: InputType

@dataclass
class BlockDefinition:
    type: str
    category: BlockCategory
    label: str
    description: str
    color: str
    inputs: List[BlockInput]
    outputs: Optional[List[BlockOutput]] = None
    icon: str = "fas fa-cube"
    
    def validate(self, data: Dict[str, Any]) -> List[str]:
        """Validate block data against schema"""
        errors = []
        
        for input_def in self.inputs:
            if input_def.required and input_def.name not in data:
                errors.append(f"Required input '{input_def.name}' is missing")
            elif input_def.name in data:
                value = data[input_def.name]
                if input_def.type == InputType.NUMBER and not isinstance(value, (int, float)):
                    errors.append(f"Input '{input_def.name}' must be a number")
                elif input_def.type == InputType.STRING and not isinstance(value, str):
                    errors.append(f"Input '{input_def.name}' must be a string")
                elif input_def.type == InputType.BOOLEAN and not isinstance(value, bool):
                    errors.append(f"Input '{input_def.name}' must be a boolean")
        
        return errors

class BlockRegistry:
    """Central registry for all block definitions"""
    
    def __init__(self):
        self._blocks: Dict[str, BlockDefinition] = {}
        self._initialize_blocks()
    
    def _initialize_blocks(self):
        """Initialize all block definitions"""
        
        # Variables Category
        self._blocks['variables_set'] = BlockDefinition(
            type='variables_set',
            category=BlockCategory.VARIABLES,
            label='Set Variable',
            description='Set a variable to a value',
            color='#4CAF50',
            inputs=[
                BlockInput('name', InputType.STRING, True, 'my_var', 'Variable name'),
                BlockInput('value', InputType.ANY, True, '', 'Value')
            ],
            icon='fas fa-save'
        )
        
        self._blocks['variables_get'] = BlockDefinition(
            type='variables_get',
            category=BlockCategory.VARIABLES,
            label='Get Variable',
            description='Get the value of a variable',
            color='#2196F3',
            inputs=[
                BlockInput('name', InputType.STRING, True, 'my_var', 'Variable name')
            ],
            outputs=[BlockOutput('value', InputType.ANY)],
            icon='fas fa-download'
        )
        
        self._blocks['variables_delete'] = BlockDefinition(
            type='variables_delete',
            category=BlockCategory.VARIABLES,
            label='Delete Variable',
            description='Delete a variable',
            color='#F44336',
            inputs=[
                BlockInput('name', InputType.STRING, True, 'my_var', 'Variable name')
            ],
            icon='fas fa-trash'
        )
        
        # Text Category
        self._blocks['text_literal'] = BlockDefinition(
            type='text_literal',
            category=BlockCategory.TEXT,
            label='Text',
            description='Create a text literal',
            color='#FF9800',
            inputs=[
                BlockInput('value', InputType.STRING, True, 'Hello World', 'Text content')
            ],
            outputs=[BlockOutput('text', InputType.STRING)],
            icon='fas fa-font'
        )
        
        self._blocks['text_concat'] = BlockDefinition(
            type='text_concat',
            category=BlockCategory.TEXT,
            label='Concatenate Text',
            description='Join multiple text values',
            color='#FF9800',
            inputs=[
                BlockInput('text1', InputType.STRING, True, '', 'First text'),
                BlockInput('text2', InputType.STRING, True, '', 'Second text')
            ],
            outputs=[BlockOutput('result', InputType.STRING)],
            icon='fas fa-link'
        )
        
        self._blocks['text_substring'] = BlockDefinition(
            type='text_substring',
            category=BlockCategory.TEXT,
            label='Substring',
            description='Extract part of a text',
            color='#FF9800',
            inputs=[
                BlockInput('text', InputType.STRING, True, '', 'Input text'),
                BlockInput('start', InputType.NUMBER, True, 0, 'Start position'),
                BlockInput('end', InputType.NUMBER, True, -1, 'End position')
            ],
            outputs=[BlockOutput('result', InputType.STRING)],
            icon='fas fa-cut'
        )
        
        self._blocks['text_length'] = BlockDefinition(
            type='text_length',
            category=BlockCategory.TEXT,
            label='Text Length',
            description='Get the length of text',
            color='#FF9800',
            inputs=[
                BlockInput('text', InputType.STRING, True, '', 'Input text')
            ],
            outputs=[BlockOutput('length', InputType.NUMBER)],
            icon='fas fa-ruler-horizontal'
        )
        
        # Math Category
        self._blocks['number_literal'] = BlockDefinition(
            type='number_literal',
            category=BlockCategory.MATH,
            label='Number',
            description='Create a number literal',
            color='#9C27B0',
            inputs=[
                BlockInput('value', InputType.NUMBER, True, 0, 'Number value')
            ],
            outputs=[BlockOutput('number', InputType.NUMBER)],
            icon='fas fa-hashtag'
        )
        
        self._blocks['math_add'] = BlockDefinition(
            type='math_add',
            category=BlockCategory.MATH,
            label='Add',
            description='Add two numbers',
            color='#9C27B0',
            inputs=[
                BlockInput('a', InputType.NUMBER, True, 0, 'First number'),
                BlockInput('b', InputType.NUMBER, True, 0, 'Second number')
            ],
            outputs=[BlockOutput('result', InputType.NUMBER)],
            icon='fas fa-plus'
        )
        
        self._blocks['math_sub'] = BlockDefinition(
            type='math_sub',
            category=BlockCategory.MATH,
            label='Subtract',
            description='Subtract two numbers',
            color='#9C27B0',
            inputs=[
                BlockInput('a', InputType.NUMBER, True, 0, 'First number'),
                BlockInput('b', InputType.NUMBER, True, 0, 'Second number')
            ],
            outputs=[BlockOutput('result', InputType.NUMBER)],
            icon='fas fa-minus'
        )
        
        self._blocks['math_mul'] = BlockDefinition(
            type='math_mul',
            category=BlockCategory.MATH,
            label='Multiply',
            description='Multiply two numbers',
            color='#9C27B0',
            inputs=[
                BlockInput('a', InputType.NUMBER, True, 0, 'First number'),
                BlockInput('b', InputType.NUMBER, True, 0, 'Second number')
            ],
            outputs=[BlockOutput('result', InputType.NUMBER)],
            icon='fas fa-times'
        )
        
        self._blocks['math_div'] = BlockDefinition(
            type='math_div',
            category=BlockCategory.MATH,
            label='Divide',
            description='Divide two numbers',
            color='#9C27B0',
            inputs=[
                BlockInput('a', InputType.NUMBER, True, 0, 'First number'),
                BlockInput('b', InputType.NUMBER, True, 1, 'Second number')
            ],
            outputs=[BlockOutput('result', InputType.NUMBER)],
            icon='fas fa-divide'
        )
        
        self._blocks['math_mod'] = BlockDefinition(
            type='math_mod',
            category=BlockCategory.MATH,
            label='Modulo',
            description='Get remainder of division',
            color='#9C27B0',
            inputs=[
                BlockInput('a', InputType.NUMBER, True, 0, 'First number'),
                BlockInput('b', InputType.NUMBER, True, 1, 'Second number')
            ],
            outputs=[BlockOutput('result', InputType.NUMBER)],
            icon='fas fa-percentage'
        )
        
        self._blocks['math_round'] = BlockDefinition(
            type='math_round',
            category=BlockCategory.MATH,
            label='Round',
            description='Round a number',
            color='#9C27B0',
            inputs=[
                BlockInput('number', InputType.NUMBER, True, 0, 'Number to round'),
                BlockInput('decimals', InputType.NUMBER, False, 0, 'Decimal places')
            ],
            outputs=[BlockOutput('result', InputType.NUMBER)],
            icon='fas fa-circle'
        )
        
        self._blocks['math_compare'] = BlockDefinition(
            type='math_compare',
            category=BlockCategory.MATH,
            label='Compare',
            description='Compare two values',
            color='#9C27B0',
            inputs=[
                BlockInput('a', InputType.ANY, True, '', 'First value'),
                BlockInput('operator', InputType.STRING, True, '==', 'Operator'),
                BlockInput('b', InputType.ANY, True, '', 'Second value')
            ],
            outputs=[BlockOutput('result', InputType.BOOLEAN)],
            icon='fas fa-balance-scale'
        )
        
        self._blocks['math_random_int'] = BlockDefinition(
            type='math_random_int',
            category=BlockCategory.MATH,
            label='Random Integer',
            description='Generate random integer',
            color='#9C27B0',
            inputs=[
                BlockInput('min', InputType.NUMBER, True, 0, 'Minimum value'),
                BlockInput('max', InputType.NUMBER, True, 100, 'Maximum value')
            ],
            outputs=[BlockOutput('result', InputType.NUMBER)],
            icon='fas fa-dice'
        )
        
        self._blocks['math_random_float'] = BlockDefinition(
            type='math_random_float',
            category=BlockCategory.MATH,
            label='Random Float',
            description='Generate random float',
            color='#9C27B0',
            inputs=[
                BlockInput('min', InputType.NUMBER, True, 0.0, 'Minimum value'),
                BlockInput('max', InputType.NUMBER, True, 1.0, 'Maximum value')
            ],
            outputs=[BlockOutput('result', InputType.NUMBER)],
            icon='fas fa-dice-d20'
        )
        
        # Actions Category
        self._blocks['send_message'] = BlockDefinition(
            type='send_message',
            category=BlockCategory.ACTIONS,
            label='Send Message',
            description='Send a message to chat',
            color='#E91E63',
            inputs=[
                BlockInput('text', InputType.STRING, True, '', 'Message text'),
                BlockInput('target', InputType.STRING, False, 'current', 'Target (current/user/channel)'),
                BlockInput('parse_mode', InputType.STRING, False, 'none', 'Parse mode (none/markdown/html)')
            ],
            icon='fas fa-paper-plane'
        )
        
        # Logic Category
        self._blocks['if_condition'] = BlockDefinition(
            type='if_condition',
            category=BlockCategory.LOGIC,
            label='If Condition',
            description='Execute code if condition is true',
            color='#3F51B5',
            inputs=[
                BlockInput('condition', InputType.BOOLEAN, True, True, 'Condition')
            ],
            icon='fas fa-code-branch'
        )
        
        self._blocks['loop'] = BlockDefinition(
            type='loop',
            category=BlockCategory.LOGIC,
            label='Loop',
            description='Repeat code multiple times',
            color='#3F51B5',
            inputs=[
                BlockInput('count', InputType.NUMBER, True, 3, 'Number of iterations')
            ],
            icon='fas fa-redo'
        )
    
    def get_block(self, block_type: str) -> Optional[BlockDefinition]:
        """Get block definition by type"""
        return self._blocks.get(block_type)
    
    def get_blocks_by_category(self, category: BlockCategory) -> List[BlockDefinition]:
        """Get all blocks in a category"""
        return [block for block in self._blocks.values() if block.category == category]
    
    def get_all_blocks(self) -> List[BlockDefinition]:
        """Get all block definitions"""
        return list(self._blocks.values())
    
    def validate_block_data(self, block_type: str, data: Dict[str, Any]) -> List[str]:
        """Validate block data"""
        block = self.get_block(block_type)
        if not block:
            return [f"Unknown block type: {block_type}"]
        return block.validate(data)
    
    def block_exists(self, block_type: str) -> bool:
        """Check if block type exists"""
        return block_type in self._blocks

# Global registry instance
BLOCK_REGISTRY = BlockRegistry()

# Block execution functions
def execute_block(block_type: str, data: Dict[str, Any], context: Dict[str, Any]) -> Any:
    """Execute a block with given data and context"""
    
    if not BLOCK_REGISTRY.block_exists(block_type):
        raise ValueError(f"Unknown block type: {block_type}")
    
    # Validate inputs
    errors = BLOCK_REGISTRY.validate_block_data(block_type, data)
    if errors:
        raise ValueError(f"Block validation failed: {', '.join(errors)}")
    
    # Execute based on block type
    if block_type == 'variables_set':
        context['variables'][data['name']] = data['value']
        return None
    
    elif block_type == 'variables_get':
        return context['variables'].get(data['name'])
    
    elif block_type == 'variables_delete':
        if data['name'] in context['variables']:
            del context['variables'][data['name']]
        return None
    
    elif block_type == 'text_literal':
        return data['value']
    
    elif block_type == 'text_concat':
        return str(data['text1']) + str(data['text2'])
    
    elif block_type == 'text_substring':
        text = str(data['text'])
        start = int(data['start'])
        end = int(data['end']) if data['end'] != -1 else len(text)
        return text[start:end]
    
    elif block_type == 'text_length':
        return len(str(data['text']))
    
    elif block_type == 'number_literal':
        return float(data['value'])
    
    elif block_type == 'math_add':
        return float(data['a']) + float(data['b'])
    
    elif block_type == 'math_sub':
        return float(data['a']) - float(data['b'])
    
    elif block_type == 'math_mul':
        return float(data['a']) * float(data['b'])
    
    elif block_type == 'math_div':
        b = float(data['b'])
        if b == 0:
            raise ValueError("Division by zero")
        return float(data['a']) / b
    
    elif block_type == 'math_mod':
        b = float(data['b'])
        if b == 0:
            raise ValueError("Modulo by zero")
        return float(data['a']) % b
    
    elif block_type == 'math_round':
        number = float(data['number'])
        decimals = int(data.get('decimals', 0))
        return round(number, decimals)
    
    elif block_type == 'math_compare':
        a = data['a']
        b = data['b']
        op = data['operator']
        
        if op == '==':
            return a == b
        elif op == '!=':
            return a != b
        elif op == '<':
            return a < b
        elif op == '<=':
            return a <= b
        elif op == '>':
            return a > b
        elif op == '>=':
            return a >= b
        else:
            raise ValueError(f"Unknown comparison operator: {op}")
    
    elif block_type == 'math_random_int':
        import random
        return random.randint(int(data['min']), int(data['max']))
    
    elif block_type == 'math_random_float':
        import random
        return random.uniform(float(data['min']), float(data['max']))
    
    elif block_type == 'send_message':
        # This will be handled by the bot runner
        return {
            'action': 'send_message',
            'text': data['text'],
            'target': data.get('target', 'current'),
            'parse_mode': data.get('parse_mode', 'none')
        }
    
    elif block_type == 'if_condition':
        return data['condition']
    
    elif block_type == 'loop':
        return int(data['count'])
    
    else:
        raise ValueError(f"No execution handler for block type: {block_type}")

# Template definitions
TEMPLATES = {
    'hello_x3': {
        'name': 'Hello x3',
        'description': 'Send hello message 3 times',
        'blocks': [
            {
                'id': 'loop_1',
                'type': 'loop',
                'data': {'count': 3},
                'position': {'x': 100, 'y': 100}
            },
            {
                'id': 'send_1',
                'type': 'send_message',
                'data': {'text': 'Hello!', 'target': 'current', 'parse_mode': 'none'},
                'position': {'x': 100, 'y': 200}
            }
        ],
        'connections': [
            {'from': 'loop_1', 'to': 'send_1'}
        ]
    },
    
    'conditional_greet': {
        'name': 'Conditional Greet',
        'description': 'Greet if name is provided',
        'blocks': [
            {
                'id': 'text_1',
                'type': 'text_literal',
                'data': {'value': 'John'},
                'position': {'x': 50, 'y': 50}
            },
            {
                'id': 'length_1',
                'type': 'text_length',
                'data': {'text': ''},  # Will be connected
                'position': {'x': 50, 'y': 150}
            },
            {
                'id': 'compare_1',
                'type': 'math_compare',
                'data': {'a': 0, 'operator': '>', 'b': 0},  # Will be connected
                'position': {'x': 50, 'y': 250}
            },
            {
                'id': 'if_1',
                'type': 'if_condition',
                'data': {'condition': True},  # Will be connected
                'position': {'x': 200, 'y': 250}
            },
            {
                'id': 'concat_1',
                'type': 'text_concat',
                'data': {'text1': 'Hi ', 'text2': ''},  # Will be connected
                'position': {'x': 200, 'y': 350}
            },
            {
                'id': 'send_1',
                'type': 'send_message',
                'data': {'text': '', 'target': 'current', 'parse_mode': 'none'},  # Will be connected
                'position': {'x': 200, 'y': 450}
            }
        ],
        'connections': [
            {'from': 'text_1', 'to': 'length_1', 'output': 'text', 'input': 'text'},
            {'from': 'length_1', 'to': 'compare_1', 'output': 'length', 'input': 'a'},
            {'from': 'compare_1', 'to': 'if_1', 'output': 'result', 'input': 'condition'},
            {'from': 'text_1', 'to': 'concat_1', 'output': 'text', 'input': 'text2'},
            {'from': 'concat_1', 'to': 'send_1', 'output': 'result', 'input': 'text'},
            {'from': 'if_1', 'to': 'send_1'}  # Statement connection
        ]
    },
    
    'math_result': {
        'name': 'Math Result',
        'description': 'Calculate and send math result',
        'blocks': [
            {
                'id': 'num_1',
                'type': 'number_literal',
                'data': {'value': 2},
                'position': {'x': 50, 'y': 50}
            },
            {
                'id': 'num_2',
                'type': 'number_literal',
                'data': {'value': 3},
                'position': {'x': 50, 'y': 150}
            },
            {
                'id': 'add_1',
                'type': 'math_add',
                'data': {'a': 0, 'b': 0},  # Will be connected
                'position': {'x': 200, 'y': 100}
            },
            {
                'id': 'text_1',
                'type': 'text_literal',
                'data': {'value': 'Sum: '},
                'position': {'x': 350, 'y': 50}
            },
            {
                'id': 'concat_1',
                'type': 'text_concat',
                'data': {'text1': '', 'text2': ''},  # Will be connected
                'position': {'x': 350, 'y': 150}
            },
            {
                'id': 'send_1',
                'type': 'send_message',
                'data': {'text': '', 'target': 'current', 'parse_mode': 'none'},  # Will be connected
                'position': {'x': 350, 'y': 250}
            }
        ],
        'connections': [
            {'from': 'num_1', 'to': 'add_1', 'output': 'number', 'input': 'a'},
            {'from': 'num_2', 'to': 'add_1', 'output': 'number', 'input': 'b'},
            {'from': 'text_1', 'to': 'concat_1', 'output': 'text', 'input': 'text1'},
            {'from': 'add_1', 'to': 'concat_1', 'output': 'result', 'input': 'text2'},
            {'from': 'concat_1', 'to': 'send_1', 'output': 'result', 'input': 'text'}
        ]
    }
}

def get_template(template_id: str) -> Optional[Dict[str, Any]]:
    """Get template by ID"""
    return TEMPLATES.get(template_id)

def get_all_templates() -> Dict[str, Dict[str, Any]]:
    """Get all templates"""
    return TEMPLATES.copy()


