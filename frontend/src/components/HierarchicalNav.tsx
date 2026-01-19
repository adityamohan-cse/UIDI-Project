import { useState } from 'react';
import { ChevronRight } from 'lucide-react';
import { HierarchicalData } from '../services/api';
import { useAppContext } from '../context/AppContext';
import './HierarchicalNav.css';

interface HierarchicalNavProps {
  data: HierarchicalData;
}

const HierarchicalNav = ({ data }: HierarchicalNavProps) => {
  const { filters, setFilters } = useAppContext();
  const [selectedDate, setSelectedDate] = useState<string>('');
  const [selectedMonth, setSelectedMonth] = useState<string>('');
  const [selectedState, setSelectedState] = useState<string>('');
  const [selectedDistrict, setSelectedDistrict] = useState<string>('');

  const handleMonthChange = (month: string) => {
    setSelectedMonth(month);
    setSelectedDate('');
    setSelectedState('');
    setSelectedDistrict('');
    setFilters({ ...filters, month, date: '', state: '', district: '', pin_code: '' });
  };

  const handleDateChange = (date: string) => {
    setSelectedDate(date);
    setSelectedMonth('');
    setSelectedState('');
    setSelectedDistrict('');
    setFilters({ ...filters, date, month: '', state: '', district: '', pin_code: '' });
  };

  const handleStateChange = (state: string) => {
    setSelectedState(state);
    setSelectedDistrict('');
    setFilters({ ...filters, state, district: '', pin_code: '' });
  };

  const handleDistrictChange = (district: string) => {
    setSelectedDistrict(district);
    setFilters({ ...filters, district, pin_code: '' });
  };

  const handlePinCodeChange = (pinCode: string) => {
    setFilters({ ...filters, pin_code: pinCode });
  };

  const getStatesForDate = () => {
    if (!selectedDate || !data.hierarchy[selectedDate]) return [];
    return Object.keys(data.hierarchy[selectedDate]);
  };

  const getDistrictsForState = () => {
    if (!selectedDate || !selectedState || !data.hierarchy[selectedDate]?.[selectedState]) return [];
    return Object.keys(data.hierarchy[selectedDate][selectedState]);
  };

  const getPinCodesForDistrict = () => {
    if (!selectedDate || !selectedState || !selectedDistrict) return [];
    const districtData = data.hierarchy[selectedDate]?.[selectedState]?.[selectedDistrict];
    return districtData?.pin_codes || [];
  };

  const getDistrictInfo = () => {
    if (!selectedDate || !selectedState || !selectedDistrict) return null;
    return data.hierarchy[selectedDate]?.[selectedState]?.[selectedDistrict];
  };

  const resetFilters = () => {
    setSelectedDate('');
    setSelectedMonth('');
    setSelectedState('');
    setSelectedDistrict('');
    setFilters({ date: '', month: '', state: '', district: '', pin_code: '', age_group: '' });
  };

  return (
    <div className="hierarchical-nav card">
      <div className="nav-header">
        <h2>Hierarchical Data Explorer</h2>
        <button className="btn btn-secondary btn-sm" onClick={resetFilters}>
          Reset Filters
        </button>
      </div>

      {/* Month Filter Dropdown */}
      <div style={{ marginBottom: '15px', padding: '10px', backgroundColor: '#f9fafb', borderRadius: '6px' }}>
        <label htmlFor="month-filter" style={{ fontWeight: '600', marginRight: '10px' }}>Filter by Month:</label>
        <select
          id="month-filter"
          value={selectedMonth}
          onChange={(e) => handleMonthChange(e.target.value)}
          className="select-input"
          style={{ minWidth: '200px' }}
        >
          <option value="">All Months</option>
          {data.metadata.unique_months?.map((month) => (
            <option key={month} value={month}>
              {month}
            </option>
          ))}
        </select>
      </div>

      <div className="breadcrumb">
        <span className={selectedDate ? '' : 'active'}>All Data</span>
        {selectedDate && (
          <>
            <ChevronRight size={16} />
            <span className={!selectedState ? 'active' : ''}>{selectedDate}</span>
          </>
        )}
        {selectedState && (
          <>
            <ChevronRight size={16} />
            <span className={!selectedDistrict ? 'active' : ''}>{selectedState}</span>
          </>
        )}
        {selectedDistrict && (
          <>
            <ChevronRight size={16} />
            <span className="active">{selectedDistrict}</span>
          </>
        )}
      </div>

      <div className="nav-grid grid grid-cols-4">
        {/* Dates */}
        <div className="nav-column">
          <h3 className="column-title">Dates</h3>
          <div className="nav-list">
            {data.metadata.unique_dates.map((date) => (
              <button
                key={date}
                className={`nav-item ${selectedDate === date ? 'active' : ''}`}
                onClick={() => handleDateChange(date)}
              >
                {date}
              </button>
            ))}
          </div>
        </div>

        {/* States */}
        <div className="nav-column">
          <h3 className="column-title">States</h3>
          <div className="nav-list">
            {selectedDate ? (
              getStatesForDate().map((state) => (
                <button
                  key={state}
                  className={`nav-item ${selectedState === state ? 'active' : ''}`}
                  onClick={() => handleStateChange(state)}
                >
                  {state}
                </button>
              ))
            ) : (
              <p className="nav-hint">Select a date first</p>
            )}
          </div>
        </div>

        {/* Districts */}
        <div className="nav-column">
          <h3 className="column-title">Districts</h3>
          <div className="nav-list">
            {selectedState ? (
              getDistrictsForState().map((district) => (
                <button
                  key={district}
                  className={`nav-item ${selectedDistrict === district ? 'active' : ''}`}
                  onClick={() => handleDistrictChange(district)}
                >
                  {district}
                </button>
              ))
            ) : (
              <p className="nav-hint">Select a state first</p>
            )}
          </div>
        </div>

        {/* Pin Codes */}
        <div className="nav-column">
          <h3 className="column-title">Pin Codes</h3>
          <div className="nav-list">
            {selectedDistrict ? (
              getPinCodesForDistrict().map((pinCode: string) => (
                <button
                  key={pinCode}
                  className={`nav-item ${filters.pin_code === pinCode ? 'active' : ''}`}
                  onClick={() => handlePinCodeChange(pinCode)}
                >
                  {pinCode}
                </button>
              ))
            ) : (
              <p className="nav-hint">Select a district first</p>
            )}
          </div>
        </div>
      </div>

      {/* Age Group Filter */}
      <div className="age-group-filter">
        <label htmlFor="age-group">Filter by Age Group:</label>
        <select
          id="age-group"
          value={filters.age_group}
          onChange={(e) => setFilters({ ...filters, age_group: e.target.value })}
          className="select-input"
        >
          <option value="">All Age Groups</option>
          {data.metadata.age_groups.map((group) => (
            <option key={group} value={group}>
              {group}
            </option>
          ))}
        </select>
      </div>

      {/* District Info Panel - Show dataset breakdown */}
      {selectedDistrict && getDistrictInfo() && (
        <div className="district-info-panel" style={{ 
          marginTop: '20px', 
          padding: '15px', 
          backgroundColor: '#f9fafb', 
          borderRadius: '8px',
          border: '1px solid #e5e7eb'
        }}>
          <h4 style={{ marginBottom: '10px', fontSize: '16px', fontWeight: '600' }}>
            📊 {selectedDistrict} - Dataset Breakdown
          </h4>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '15px' }}>
            <div style={{ textAlign: 'center', padding: '10px', backgroundColor: '#fff', borderRadius: '6px' }}>
              <div style={{ fontSize: '12px', color: '#6b7280', marginBottom: '5px' }}>🔵 Biometric Data</div>
              <div style={{ fontSize: '20px', fontWeight: 'bold', color: '#3b82f6' }}>
                {getDistrictInfo()?.dataset_breakdown?.biometric?.toLocaleString() || 0}
              </div>
            </div>
            <div style={{ textAlign: 'center', padding: '10px', backgroundColor: '#fff', borderRadius: '6px' }}>
              <div style={{ fontSize: '12px', color: '#6b7280', marginBottom: '5px' }}>🟢 Enrollment Data</div>
              <div style={{ fontSize: '20px', fontWeight: 'bold', color: '#10b981' }}>
                {getDistrictInfo()?.dataset_breakdown?.enrollment?.toLocaleString() || 0}
              </div>
            </div>
            <div style={{ textAlign: 'center', padding: '10px', backgroundColor: '#fff', borderRadius: '6px' }}>
              <div style={{ fontSize: '12px', color: '#6b7280', marginBottom: '5px' }}>🟠 Demographic Data</div>
              <div style={{ fontSize: '20px', fontWeight: 'bold', color: '#f59e0b' }}>
                {getDistrictInfo()?.dataset_breakdown?.demographic?.toLocaleString() || 0}
              </div>
            </div>
          </div>
          <div style={{ marginTop: '10px', textAlign: 'center', fontSize: '14px', color: '#6b7280' }}>
            Total Records: <strong>{getDistrictInfo()?.total_records?.toLocaleString() || 0}</strong>
          </div>
        </div>
      )}
    </div>
  );
};

export default HierarchicalNav;
