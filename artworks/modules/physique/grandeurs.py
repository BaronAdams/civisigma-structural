from abc import ABC, abstractmethod

class PhysicalQuantity(ABC):
    def __init__(self, value: float, unit: str):
        self._value = value
        self._unit = unit

    @abstractmethod
    def to(self, target_unit: str) -> float:
        """Convert to another unit"""
        pass

    def __repr__(self):
        return f"{self._value} {self._unit}"

    def value(self):
        return self._value
    
    

class Moment(PhysicalQuantity):
    _conversion_to_base = {
        'N.m': 1e-3,
        'kN.m': 1.0,
        'MN.m': 1e3,
    }

    _conversion_from_base = {
        'N.m': 1e3,
        'kN.m': 1.0,
        'MN.m': 1e-3,
    }

    def __init__(self, value: float, unit: str = 'kN.m'):
        if unit not in Moment._conversion_to_base:
            raise ValueError(f"Unité invalide : {unit}")
        base_value = value * Moment._conversion_to_base[unit]
        super().__init__(base_value, 'kN.m')  # Stocker en kN·m

    def to(self, target_unit: str) -> float:
        if target_unit not in Moment._conversion_from_base:
            raise ValueError(f"Unité cible invalide : {target_unit}")
        return self._value * Moment._conversion_from_base[target_unit]

    def to_Nm(self):
        return self.to('N.m')

    def to_kNm(self):
        return self.to('kN.m')

    def to_MNm(self):
        return self.to('MN.m')


class Force(PhysicalQuantity):
    _conversion_to_base = {
        'N': 1e-3,
        'kN': 1.0,
        'MN': 1e3,
    }

    _conversion_from_base = {
        'N': 1e3,
        'kN': 1.0,
        'MN': 1e-3,
    }

    def __init__(self, value: float, unit: str = 'kN'):
        if unit not in Force._conversion_to_base:
            raise ValueError(f"Unité invalide : {unit}")
        base_value = value * Force._conversion_to_base[unit]
        super().__init__(base_value, 'kN')

    def to(self, target_unit: str) -> float:
        if target_unit not in Force._conversion_from_base:
            raise ValueError(f"Unité cible invalide : {target_unit}")
        return self._value * Force._conversion_from_base[target_unit]

    def to_N(self):
        return self.to('N')

    def to_kN(self):
        return self.to('kN')

    def to_MN(self):
        return self.to('MN')
    
class ForceLineique(PhysicalQuantity):
    _conversion_to_base = {
        'N/m': 1e-3,
        'kN/m': 1.0,
        'MN/m': 1e3,
    }

    _conversion_from_base = {
        'N/m': 1e3,
        'kN/m': 1.0,
        'MN/m': 1e-3,
    }

    def __init__(self, value: float, unit: str = 'kN/m'):
        if unit not in ForceLineique._conversion_to_base:
            raise ValueError(f"Unité invalide : {unit}")
        base_value = value * ForceLineique._conversion_to_base[unit]
        super().__init__(base_value, 'kN/m')

    def to(self, target_unit: str) -> float:
        if target_unit not in ForceLineique._conversion_from_base:
            raise ValueError(f"Unité cible invalide : {target_unit}")
        return self._value * ForceLineique._conversion_from_base[target_unit]

    def to_N_per_m(self):
        return self.to('N/m')

    def to_kN_per_m(self):
        return self.to('kN/m')

    def to_MN_per_m(self):
        return self.to('MN/m')
    

class Length(PhysicalQuantity):
    _conversion_to_base = {
        'mm': 1e-3,
        'cm': 1e-2,
        'm': 1.0,
    }

    _conversion_from_base = {
        'mm': 1e3,
        'cm': 1e2,
        'm': 1.0,
    }

    def __init__(self, value: float, unit: str = 'm'):
        if unit not in Length._conversion_to_base:
            raise ValueError(f"Unité invalide : {unit}")
        base_value = value * Length._conversion_to_base[unit]
        super().__init__(base_value, 'm')

    def to(self, target_unit: str) -> float:
        if target_unit not in Length._conversion_from_base:
            raise ValueError(f"Unité cible invalide : {target_unit}")
        return self._value * Length._conversion_from_base[target_unit]

    def to_mm(self):
        return self.to('mm')

    def to_cm(self):
        return self.to('cm')

    def to_m(self):
        return self.to('m')


class Area(PhysicalQuantity):
    _conversion_to_base = {
        'mm2': 1e-6,
        'cm2': 1e-4,
        'm2': 1.0,
    }

    _conversion_from_base = {
        'mm2': 1e6,
        'cm2': 1e4,
        'm2': 1.0,
    }

    def __init__(self, value: float, unit: str = 'm2'):
        if unit not in Area._conversion_to_base:
            raise ValueError(f"Unité invalide : {unit}")
        base_value = value * Area._conversion_to_base[unit]
        super().__init__(base_value, 'm2')  # Stockage interne en m²

    def to(self, target_unit: str) -> float:
        if target_unit not in Area._conversion_from_base:
            raise ValueError(f"Unité cible invalide : {target_unit}")
        return self._value * Area._conversion_from_base[target_unit]

    def to_mm2(self):
        return self.to('mm2')

    def to_cm2(self):
        return self.to('cm2')

    def to_m2(self):
        return self.to('m2')


class Inertia(PhysicalQuantity):
    _conversion_to_base = {
        'mm4': 1e-12,
        'cm4': 1e-8,
        'm4': 1.0,
    }

    _conversion_from_base = {
        'mm4': 1e12,
        'cm4': 1e8,
        'm4': 1.0,
    }

    def __init__(self, value: float, unit: str = 'm4'):
        if unit not in Inertia._conversion_to_base:
            raise ValueError(f"Unité invalide : {unit}")
        base_value = value * Inertia._conversion_to_base[unit]
        super().__init__(base_value, 'm4')

    def to(self, target_unit: str) -> float:
        if target_unit not in Inertia._conversion_from_base:
            raise ValueError(f"Unité cible invalide : {target_unit}")
        return self._value * Inertia._conversion_from_base[target_unit]

    def to_mm4(self):
        return self.to('mm4')

    def to_cm4(self):
        return self.to('cm4')

    def to_m4(self):
        return self.to('m4')


class Stress(PhysicalQuantity):
    _conversion_to_base = {
        'Pa': 1.0,
        'kPa': 1e3,
        'MPa': 1e6,
        'GPa': 1e9,
    }

    _conversion_from_base = {
        'Pa': 1.0,
        'kPa': 1e-3,
        'MPa': 1e-6,
        'GPa': 1e-9,
    }

    def __init__(self, value: float, unit: str = 'Pa'):
        if unit not in Stress._conversion_to_base:
            raise ValueError(f"Unité invalide : {unit}")
        base_value = value * Stress._conversion_to_base[unit]
        super().__init__(base_value, 'Pa')

    def to(self, target_unit: str) -> float:
        if target_unit not in Stress._conversion_from_base:
            raise ValueError(f"Unité cible invalide : {target_unit}")
        return self._value * Stress._conversion_from_base[target_unit]

    def to_Pa(self):
        return self.to('Pa')

    def to_kPa(self):
        return self.to('kPa')

    def to_MPa(self):
        return self.to('MPa')

    def to_GPa(self):
        return self.to('GPa')

