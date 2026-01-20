"""
Unit tests for the visualization module.

Tests histogram plotting and result display functions.
"""

import pytest
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend for testing
import matplotlib.pyplot as plt
from unittest.mock import patch, MagicMock


class TestPlotResults:
    """Tests for plot_results function."""
    
    def test_returns_figure(self):
        """Should return a matplotlib Figure."""
        from quantum_demo.utils.visualization import plot_results
        
        counts = {'00': 512, '11': 488}
        fig = plot_results(counts)
        
        assert isinstance(fig, plt.Figure)
        plt.close(fig)
    
    def test_handles_single_state(self):
        """Should handle results with a single state."""
        from quantum_demo.utils.visualization import plot_results
        
        counts = {'00': 1000}
        fig = plot_results(counts)
        
        assert isinstance(fig, plt.Figure)
        plt.close(fig)
    
    def test_handles_many_states(self):
        """Should handle results with many states."""
        from quantum_demo.utils.visualization import plot_results
        
        counts = {f'{i:04b}': 100 for i in range(16)}  # 4-qubit results
        fig = plot_results(counts)
        
        assert isinstance(fig, plt.Figure)
        plt.close(fig)
    
    def test_custom_title(self):
        """Should use custom title when provided."""
        from quantum_demo.utils.visualization import plot_results
        
        counts = {'0': 500, '1': 500}
        fig = plot_results(counts, title="Custom Title")
        
        ax = fig.axes[0]
        assert ax.get_title() == "Custom Title"
        plt.close(fig)
    
    def test_saves_to_file(self, tmp_path):
        """Should save figure when save_path provided."""
        from quantum_demo.utils.visualization import plot_results
        
        counts = {'0': 500, '1': 500}
        save_path = tmp_path / "test_fig.png"
        
        fig = plot_results(counts, save_path=str(save_path))
        
        assert save_path.exists()
        plt.close(fig)
    
    def test_correct_bar_count(self):
        """Should have one bar per state."""
        from quantum_demo.utils.visualization import plot_results
        
        counts = {'00': 250, '01': 250, '10': 250, '11': 250}
        fig = plot_results(counts)
        
        ax = fig.axes[0]
        bars = [p for p in ax.patches]
        
        assert len(bars) == 4
        plt.close(fig)


class TestPlotComparison:
    """Tests for plot_comparison function."""
    
    def test_returns_figure(self):
        """Should return a matplotlib Figure."""
        from quantum_demo.utils.visualization import plot_comparison
        
        counts1 = {'00': 500, '11': 500}
        counts2 = {'00': 480, '11': 520}
        
        fig = plot_comparison([counts1, counts2], labels=['A', 'B'])
        
        assert isinstance(fig, plt.Figure)
        plt.close(fig)
    
    def test_handles_different_states(self):
        """Should handle result sets with different states."""
        from quantum_demo.utils.visualization import plot_comparison
        
        sim_counts = {'00': 500, '11': 500}
        hw_counts = {'00': 480, '01': 10, '10': 10, '11': 500}
        
        fig = plot_comparison(
            [sim_counts, hw_counts],
            labels=['Simulator', 'Hardware']
        )
        
        assert isinstance(fig, plt.Figure)
        plt.close(fig)
    
    def test_legend_present(self):
        """Should include a legend."""
        from quantum_demo.utils.visualization import plot_comparison
        
        counts1 = {'0': 500, '1': 500}
        counts2 = {'0': 450, '1': 550}
        
        fig = plot_comparison([counts1, counts2], labels=['Run 1', 'Run 2'])
        
        ax = fig.axes[0]
        legend = ax.get_legend()
        assert legend is not None
        plt.close(fig)


class TestPlotProbabilityDistribution:
    """Tests for plot_probability_distribution function."""
    
    def test_returns_figure(self):
        """Should return a matplotlib Figure."""
        from quantum_demo.utils.visualization import plot_probability_distribution
        
        counts = {'00': 500, '11': 500}
        fig = plot_probability_distribution(counts)
        
        assert isinstance(fig, plt.Figure)
        plt.close(fig)
    
    def test_y_axis_is_probability(self):
        """Y-axis should be probability (0-1 range)."""
        from quantum_demo.utils.visualization import plot_probability_distribution
        
        counts = {'0': 250, '1': 750}  # 25% and 75%
        fig = plot_probability_distribution(counts)
        
        ax = fig.axes[0]
        ymin, ymax = ax.get_ylim()
        
        assert ymin >= 0
        assert ymax <= 1.5  # Allow some padding
        plt.close(fig)


class TestDisplayCountsTable:
    """Tests for display_counts_table function."""
    
    def test_returns_string(self):
        """Should return a formatted string."""
        from quantum_demo.utils.visualization import display_counts_table
        
        counts = {'00': 512, '11': 488}
        result = display_counts_table(counts)
        
        assert isinstance(result, str)
    
    def test_contains_all_states(self):
        """Should include all states in output."""
        from quantum_demo.utils.visualization import display_counts_table
        
        counts = {'00': 300, '01': 200, '10': 200, '11': 300}
        result = display_counts_table(counts)
        
        assert '|00⟩' in result
        assert '|01⟩' in result
        assert '|10⟩' in result
        assert '|11⟩' in result
    
    def test_contains_counts(self):
        """Should include count values."""
        from quantum_demo.utils.visualization import display_counts_table
        
        counts = {'0': 750, '1': 250}
        result = display_counts_table(counts)
        
        assert '750' in result
        assert '250' in result
    
    def test_contains_percentages(self):
        """Should include percentage values."""
        from quantum_demo.utils.visualization import display_counts_table
        
        counts = {'0': 500, '1': 500}
        result = display_counts_table(counts)
        
        assert '50.0%' in result
    
    def test_contains_total(self):
        """Should include total shot count."""
        from quantum_demo.utils.visualization import display_counts_table
        
        counts = {'0': 600, '1': 400}
        result = display_counts_table(counts)
        
        assert 'Total shots: 1000' in result
    
    def test_table_formatting(self):
        """Should have table border characters."""
        from quantum_demo.utils.visualization import display_counts_table
        
        counts = {'0': 500, '1': 500}
        result = display_counts_table(counts)
        
        # Check for box-drawing characters
        assert '┌' in result
        assert '┐' in result
        assert '└' in result
        assert '┘' in result
        assert '│' in result


class TestVisualizationIntegration:
    """Integration tests combining visualization with circuit results."""
    
    def test_visualize_real_circuit_results(self):
        """Should visualize actual quantum circuit results."""
        from quantum_demo.utils.visualization import plot_results
        from quantum_demo.utils.backends import run_circuit
        from qiskit import QuantumCircuit
        
        # Create and run a simple circuit
        qc = QuantumCircuit(2, 2)
        qc.h(0)
        qc.cx(0, 1)
        qc.measure([0, 1], [0, 1])
        
        counts = run_circuit(qc, shots=100, use_simulator=True)
        
        # Visualize results
        fig = plot_results(counts, title="Bell State Test")
        
        assert isinstance(fig, plt.Figure)
        plt.close(fig)
    
    def test_compare_multiple_runs(self):
        """Should compare results from multiple circuit runs."""
        from quantum_demo.utils.visualization import plot_comparison
        from quantum_demo.utils.backends import run_circuit
        from qiskit import QuantumCircuit
        
        qc = QuantumCircuit(1, 1)
        qc.h(0)
        qc.measure(0, 0)
        
        # Run circuit multiple times
        results = []
        for _ in range(3):
            counts = run_circuit(qc, shots=100, use_simulator=True)
            results.append(counts)
        
        # Compare runs
        fig = plot_comparison(results, labels=['Run 1', 'Run 2', 'Run 3'])
        
        assert isinstance(fig, plt.Figure)
        plt.close(fig)
