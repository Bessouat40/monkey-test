use crate::models::{Position};

#[derive(PartialEq, Debug)]
pub struct Field {
    width: i32,
    height: i32,
}

impl Default for Field {
    fn default() -> Self {
        Self { width: 100, height: 100 }
    }
}

impl Field {

    #[allow(dead_code)]
    pub fn new(width: i32, height: i32) -> Self {
        Self {
            width,
            height,
        }
    }

    pub fn check_position(&self, position: &Position) -> bool {
        if (position.x < 0) || (position.y < 0) {
            return false;
        } else if (position.x >= self.width) || (position.y >= self.height) {
            return false;
        }
        true
    }
}

#[cfg(test)]
mod test {
    use super::{Field, Position};

    #[test]
    fn test_construction() {
        let default_field = Field::default();
        let new_field = Field::new(1, 3);
        assert!(default_field.height == 100 && default_field.width == 100);
        assert!(new_field.height == 3 && new_field.width == 1);
    }

    #[test]
    fn test_check_position() {
        let position1 = Position::new(1, 1);
        let position2 = Position::new(5, 5);
        let field = Field::new(3, 3);
        let is_inside1 = field.check_position(&position1);
        let is_inside2 = field.check_position(&position2);
        assert!(is_inside1);
        assert!(!is_inside2);
    }
}