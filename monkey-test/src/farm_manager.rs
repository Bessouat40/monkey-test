use tokio::time::{sleep, Duration};

use crate::models::{Position, Instruction, Rotation};
use crate::field::Field;
use crate::tractor::Tractor;

pub struct FarmManager {
    field: Field,
    tractor: Tractor,
}

impl FarmManager {
    pub fn new() -> Self {
        Self {
            field: Field::default(),
            tractor: Tractor::new(),
        }
    }

    fn log_position(&self) {
        println!(
            "Tractor position: ({}, {}, {})",
            self.tractor.position.x,
            self.tractor.position.y,
            self.tractor.orientation
        );
    }

    pub async fn execute_instruction(&mut self, instruction: Instruction) {
        match instruction {
            Instruction::D => {
                self.tractor.rotate_tractor(Rotation::ClockWise);
                sleep(Duration::from_millis(100)).await;
            },
            Instruction::G => {
                self.tractor.rotate_tractor(Rotation::CounterClockWise);
                sleep(Duration::from_millis(100)).await;
            },
            Instruction::A(n) => {
                for _ in 0..n {
                    let new_position = self.tractor.estimate_new_position(1);
                    if self.field.check_position(&new_position) {
                        self.tractor.update_position(new_position);
                        sleep(Duration::from_millis(500)).await;
                    } else {
                        eprintln!("Warning: Tractor reached the edge of the field, stopping movement.");
                        break;
                    }
                }
            },
            Instruction::S(x, y, orientation) => {
                let new_position = Position::new(x, y);
                self.tractor.update_orientation(orientation);
                if self.field.check_position(&new_position) {
                    self.tractor.update_position(new_position);
                }
            }
        }
        self.log_position();
    }
}

#[cfg(test)]
mod tests {

    use super::{Tractor, Field, FarmManager};
    use crate::models::{Position, Instruction, Orientation};

    fn init_tractor(farm_manager: &mut FarmManager) {
        let neutral_position = Position::new(0, 0);
        farm_manager.tractor.update_position(neutral_position);
        let neutral_orientation = Orientation::North;
        farm_manager.tractor.update_orientation(neutral_orientation);
    }

    #[test]
    fn test_farm_manager_constructor() {
        let fm = FarmManager::new();
        assert_eq!(fm.tractor, Tractor::new());
        assert_eq!(fm.field, Field::default());
    }

    #[tokio::test]
    async fn test_farm_manager_execute_instruction() {
        let mut fm = FarmManager::new();
        
        let instruction_d = Instruction::D;
        fm.execute_instruction(instruction_d).await;
        assert_eq!(fm.tractor.orientation, Orientation::East);
        init_tractor(&mut fm);

        let instruction_a = Instruction::A(1);
        fm.execute_instruction(instruction_a).await;
        assert_eq!(fm.tractor.position, Position::new(0, 1));
        init_tractor(&mut fm);

        let instruction_g = Instruction::G;
        fm.execute_instruction(instruction_g).await;
        assert_eq!(fm.tractor.orientation, Orientation::West);
        init_tractor(&mut fm);

        let instruction_s = Instruction::S(1, 1, Orientation::East);
        fm.execute_instruction(instruction_s).await;
        assert_eq!(fm.tractor.position, Position::new(1, 1));
        assert_eq!(fm.tractor.orientation, Orientation::East);
    }
}