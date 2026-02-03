export interface EquipmentData {
  'Equipment Name': string;
  'Type': string;
  'Flowrate': number;
  'Pressure': number;
  'Temperature': number;
}

export interface Dataset {
  id: number;
  file_name: string;
  uploaded_at: string;
  total_records: number;
  avg_flowrate: number;
  avg_pressure: number;
  avg_temperature: number;
  equipment_type_distribution: Record<string, number>;
  max_flowrate: number;
  min_flowrate: number;
  max_pressure: number;
  min_pressure: number;
  max_temperature: number;
  min_temperature: number;
}

export interface AuthResponse {
  access: string;
  refresh: string;
  user: {
    username: string;
  };
}

export interface LoginCredentials {
  username: string;
  password: string;
}