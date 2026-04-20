use std::fmt;

#[derive(Debug)]
pub enum InstructionError {
    UnknownInstruction(String),
    InvalidParameter(String),
    MissingParameter(&'static str),
}

impl fmt::Display for InstructionError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            InstructionError::UnknownInstruction(s) => write!(f, "Unknown instruction: '{}'", s),
            InstructionError::InvalidParameter(s) => write!(f, "Invalid parameter: '{}'", s),
            InstructionError::MissingParameter(s) => write!(f, "Missing parameter: {}", s),
        }
    }
}

#[derive(Clone, Copy, PartialEq, Debug)]
pub enum Orientation {
    North,
    South,
    East,
    West,
}

impl fmt::Display for Orientation {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        let lettre = match self {
            Orientation::East => "E",
            Orientation::West => "O",
            Orientation::South => "S",
            Orientation::North => "N",
        };
        write!(f, "{}", lettre)
    }
}

impl Orientation {
    pub fn rotate_clock_wise(&self) -> Self {
        match self {
            Orientation::North => Orientation::East,
            Orientation::East => Orientation::South,
            Orientation::South => Orientation::West,
            Orientation::West => Orientation::North,
        }
    }

    pub fn rotate_counter_clock_wise(&self) -> Self {
        match self {
            Orientation::North => Orientation::West,
            Orientation::East => Orientation::North,
            Orientation::South => Orientation::East,
            Orientation::West => Orientation::South,
        }
    }
}

#[derive(Default, Clone, Copy, PartialEq, Debug)]
pub struct Position {
    pub x: i32,
    pub y: i32,
}

impl Position {
    pub fn new(x: i32, y: i32) -> Self {
        Self {
            x,
            y,
        }
    }

    fn move_north(&self, n: i32) -> Position {
        Position {
            x: self.x,
            y: self.y + n,
        }
    }

    fn move_south(&self, n: i32) -> Position {
        Position {
            x: self.x,
            y: self.y - n,
        }
    }

    fn move_west(&self, n: i32) -> Position {
        Position {
            x: self.x - n,
            y: self.y,
        }
    }

    fn move_east(&self, n: i32) -> Position {
        Position {
            x: self.x + n,
            y: self.y,
        }
    }

    pub fn move_position(&self, n: i32, orientation: Orientation) -> Position {
        match orientation {
            Orientation::North => self.move_north(n),
            Orientation::South => self.move_south(n),
            Orientation::West => self.move_west(n),
            Orientation::East => self.move_east(n),
        }
    }
}

pub enum Rotation {
    ClockWise,
    CounterClockWise,
}

pub enum Instruction {
    D,
    G,
    A(i32),
    S(i32, i32, Orientation),
}

impl Instruction {
    pub fn parse(raw: &str) -> Result<Self, InstructionError> {
        let s = raw.trim();

        match s {
            "D" => Ok(Instruction::D),
            "G" => Ok(Instruction::G),

            _ if s.starts_with("A(") && s.ends_with(')') => {
                let inner = &s[2..s.len() - 1];

                let n = inner.trim().parse::<i32>()
                    .map_err(|_| InstructionError::InvalidParameter(inner.to_string()))?;
                Ok(Instruction::A(n))
            }

            _ if s.starts_with("S(") && s.ends_with(')') => {
                let inner = &s[2..s.len() - 1];

                let parts: Vec<&str> = inner.split(',').map(|p| p.trim()).collect();

                if parts.len() != 3 {
                    return Err(InstructionError::MissingParameter(
                        "S requires 3 parameters: x, y, direction"
                    ));
                }

                let x = parts[0].parse::<i32>()
                    .map_err(|_| InstructionError::InvalidParameter(parts[0].to_string()))?;
                let y = parts[1].parse::<i32>()
                    .map_err(|_| InstructionError::InvalidParameter(parts[1].to_string()))?;

                let orientation = match parts[2] {
                    "N" => Orientation::North,
                    "S" => Orientation::South,
                    "E" => Orientation::East,
                    "O" => Orientation::West,
                    _ => return Err(InstructionError::InvalidParameter(
                        format!("unknown orientation: {}", parts[2])
                    )),
                };

                Ok(Instruction::S(x, y, orientation))
            }

            _ => Err(InstructionError::UnknownInstruction(s.to_string())),
        }
    }
}