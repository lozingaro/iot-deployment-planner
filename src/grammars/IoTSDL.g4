grammar IoTSDL;

/* grammar for iot system description language */

system
  : OBJ_OPEN APPLICATION IS application AND INFRASTRUCTURE IS infrastructure OBJ_CLOSE 
  | OBJ_EMPTY 
  ;

application
  : OBJ_OPEN COMPONENTS IS ( LIST_OPEN software_component ( AND software_component )* LIST_CLOSE | LIST_EMPTY ) AND LINKS IS ( LIST_OPEN desired_link ( AND desired_link )* LIST_CLOSE | LIST_EMPTY ) OBJ_CLOSE
  | OBJ_EMPTY 
  ;

software_component
  : OBJ_OPEN NAME IS STRING AND SOFTWARE IS ( LIST_OPEN STRING (AND STRING)* LIST_CLOSE | LIST_EMPTY ) AND HARDWARE IS required_hardware AND THINGS IS ( LIST_OPEN required_thing ( AND required_thing )* LIST_CLOSE | LIST_EMPTY ) OBJ_CLOSE
  | OBJ_EMPTY
  ;

required_hardware
  : OBJ_OPEN ( VM_TYPE IS STRING | CORES IS NUMBER AND RAM IS NUMBER AND STORAGE AND NUMBER ) AND COST IS NUMBER OBJ_CLOSE
  | OBJ_EMPTY
  ;

required_thing
  : OBJ_OPEN NAME IS STRING AND QOS IS required_qos_profile AND INVOKES IS NUMBER OBJ_CLOSE
  | OBJ_EMPTY
  ;

required_qos_profile
  : OBJ_OPEN TO IS qos_profile AND FROM IS qos_profile OBJ_CLOSE
  | OBJ_EMPTY
  ;

qos_profile
  : OBJ_OPEN LATENCY IS NUMBER AND BANDWIDTH IS NUMBER OBJ_CLOSE
  | OBJ_EMPTY
  ;

desired_link
  : OBJ_OPEN FROM IS STRING AND TO IS STRING AND LATENCY IS NUMBER AND UPLOAD IS NUMBER AND DOWNLOAD IS NUMBER OBJ_CLOSE
  | OBJ_EMPTY
  ;

infrastructure
  : OBJ_OPEN NODES IS available_nodes AND LINKS IS ( LIST_OPEN existing_link (AND existing_link)* LIST_CLOSE | LIST_EMPTY ) AND THINGS IS ( LIST_OPEN deployed_thing (AND deployed_thing)* LIST_CLOSE | LIST_EMPTY ) OBJ_CLOSE
  | OBJ_EMPTY 
  ;

available_nodes
  : OBJ_OPEN CLOUD IS ( LIST_OPEN node ( AND node )* LIST_CLOSE | LIST_EMPTY ) ( AND 'fog' IS ( LIST_OPEN node ( AND node )* LIST_CLOSE | LIST_EMPTY ) )? OBJ_CLOSE
  | OBJ_EMPTY
  ;

node
  : OBJ_OPEN NAME IS STRING AND SOFTWARE IS ( LIST_OPEN provided_consumable ( AND provided_consumable )* LIST_CLOSE | LIST_EMPTY ) AND LONGITUDE IS NUMBER AND LATITUDE IS NUMBER AND HARDWARE IS provided_hardware ( AND VM_TYPE IS ( LIST_OPEN provided_consumable ( AND provided_consumable )* LIST_CLOSE | LIST_EMPTY )  )? OBJ_CLOSE
  | OBJ_EMPTY
  ;

provided_consumable
  : LIST_OPEN STRING AND NUMBER LIST_CLOSE
  ;

provided_hardware
  : OBJ_OPEN CORES IS NUMBER AND CORES_COST IS NUMBER AND RAM IS NUMBER AND RAM_COST IS NUMBER AND STORAGE IS NUMBER AND STORAGE_COST IS NUMBER OBJ_CLOSE
  | OBJ_EMPTY
  ;

existing_link
  : OBJ_OPEN FROM IS STRING AND TO IS STRING AND DOWNLOAD IS ( LIST_OPEN provided_qos ( AND provided_qos )* LIST_CLOSE | LIST_EMPTY ) AND UPLOAD IS ( LIST_OPEN provided_qos ( AND provided_qos )* LIST_CLOSE | LIST_EMPTY ) OBJ_CLOSE 
  | OBJ_EMPTY
  ;

provided_qos
  : OBJ_OPEN QOS IS qos_profile AND PERCENTAGE IS NUMBER OBJ_CLOSE
  | OBJ_EMPTY
  ;

deployed_thing
  : OBJ_OPEN NAME IS STRING AND TYPE IS STRING AND LONGITUDE IS NUMBER AND LATITUDE IS NUMBER AND FOG_NODE IS STRING AND COST IS NUMBER
  | OBJ_EMPTY
  ;

/* literals constants */

AND
  : ','
  ;

IS
  : ':'
  ;

OBJ_OPEN
  : '{'
  ;

OBJ_CLOSE
  : '}'
  ;

LIST_OPEN
  : '['
  ;

LIST_CLOSE
  : ']'
  ;

LIST_EMPTY
  : LIST_OPEN LIST_CLOSE
  ;

OBJ_EMPTY
  : OBJ_OPEN OBJ_CLOSE
  ;

/* labels for keys */

APPLICATION
  : '"application"'
  ;

INFRASTRUCTURE
  : '"infrastructure"'
  ;

COMPONENTS
  : '"components"'
  ;

LINKS
  : '"links"'
  ;

NAME
  : '"name"'
  ;

SOFTWARE
  : '"software'
  ;

HARDWARE
  : '"hardware"'
  ;

INVOKES
  : '"invokes"'
  ;

LATENCY
  : '"latency"'
  ;

BANDWIDTH
  : '"bandwidth"'
  ;

CORES
  : '"cores"'
  ;

CORES_COST
  : '"cores_cost"'
  ;

RAM
  : '"ram"'
  ;

RAM_COST
  : '"ram_cost"'
  ; 

STORAGE
  : '"storage"'
  ;

STORAGE_COST
  : 'storage_cost'
  ;

FROM 
  : '"from"' 
  ;

TO
  : '"to"'
  ;

UPLOAD
  : '"upload"'
  ;

DOWNLOAD
  : '"download"'
  ;

QOS
  : '"qos"'
  ;

PERCENTAGE
  : '"percentage"'
  ;

THINGS
  : '"things"'
  ;

VM_TYPE
  : '"vm_type"'
  ;

NODES
  : '"nodes"'
  ;

CLOUD
  : '"cloud"'
  ;

FOG
  : '"fog"'
  ;

LATITUDE
  : '"y"'
  ;

LONGITUDE
  : '"x"'
  ;

COST
  : '"cost"'
  ;

FOG_NODE
  : '"fog_node"'
  ;

TYPE
  : '"type"'
  ;

/* types and utilities */

STRING
   : '"' (ESC | SAFECODEPOINT)* '"'
   ;

fragment ESC
   : '\\' (["\\/bfnrt] | UNICODE)
   ;

fragment UNICODE
   : 'u' HEX HEX HEX HEX
   ;

fragment HEX
   : [0-9a-fA-F]
   ;

fragment SAFECODEPOINT
   : ~ ["\\\u0000-\u001F]
   ;

NUMBER
   : '-'? INT ('.' [0-9] +)? EXP?
   ;

fragment INT
   : '0' | [1-9] [0-9]*
   ;

fragment EXP
   : [Ee] [+\-]? INT
   ;
WS
   : [ \t\n\r] + -> skip
   ;