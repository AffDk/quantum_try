"""
Quantum Measurement Visualization.

This module provides functions for visualizing quantum measurement results
as histograms, making it easy to understand quantum computation outcomes.

Example:
    >>> from quantum_demo.utils.visualization import plot_results
    >>> counts = {'00': 512, '11': 488}
    >>> plot_results(counts, title="Bell State Measurement")
"""

from typing import Dict, Optional
import matplotlib.pyplot as plt
import numpy as np


def plot_results(
    counts: Dict[str, int],
    title: str = "Quantum Measurement Results",
    figsize: tuple = (10, 6),
    color: str = "#6929C4",
    show_percentages: bool = True,
    save_path: Optional[str] = None
) -> plt.Figure:
    """
    Plot measurement results as a bar chart histogram.
    
    Creates a clear visualization of quantum measurement outcomes,
    showing the count for each measured state.
    
    Args:
        counts: Dictionary mapping states to counts, e.g., {'00': 512, '11': 488}
        title: Title for the plot
        figsize: Figure size as (width, height) in inches
        color: Bar color (default: IBM Quantum purple)
        show_percentages: If True, show percentages above bars
        save_path: If provided, save figure to this path
        
    Returns:
        matplotlib.figure.Figure: The created figure
        
    Example:
        >>> counts = {'00': 512, '01': 10, '10': 15, '11': 463}
        >>> fig = plot_results(counts, title="My Quantum Result")
        >>> plt.show()
    """
    # Sort states for consistent display
    states = sorted(counts.keys())
    values = [counts[state] for state in states]
    total = sum(values)
    
    # Create figure
    fig, ax = plt.subplots(figsize=figsize)
    
    # Create bar chart
    x_pos = np.arange(len(states))
    bars = ax.bar(x_pos, values, color=color, edgecolor='white', linewidth=1.5)
    
    # Add value labels
    for i, (bar, value) in enumerate(zip(bars, values)):
        height = bar.get_height()
        if show_percentages:
            percentage = (value / total) * 100
            label = f'{value}\n({percentage:.1f}%)'
        else:
            label = str(value)
        ax.annotate(
            label,
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 3),  # 3 points vertical offset
            textcoords="offset points",
            ha='center',
            va='bottom',
            fontsize=10,
            fontweight='bold'
        )
    
    # Format axes
    ax.set_xticks(x_pos)
    ax.set_xticklabels([f'|{state}⟩' for state in states], fontsize=12)
    ax.set_xlabel('Measured State', fontsize=12)
    ax.set_ylabel('Count', fontsize=12)
    ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
    
    # Add grid for readability
    ax.yaxis.grid(True, linestyle='--', alpha=0.7)
    ax.set_axisbelow(True)
    
    # Add total shots annotation
    ax.text(
        0.98, 0.98,
        f'Total shots: {total}',
        transform=ax.transAxes,
        ha='right',
        va='top',
        fontsize=10,
        style='italic',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5)
    )
    
    plt.tight_layout()
    
    # Save if path provided
    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"Figure saved to: {save_path}")
    
    return fig


def plot_comparison(
    counts_list: list,
    labels: list,
    title: str = "Quantum Results Comparison",
    figsize: tuple = (12, 6),
    colors: Optional[list] = None
) -> plt.Figure:
    """
    Compare multiple measurement results side by side.
    
    Useful for comparing simulator vs hardware results, or different
    circuit configurations.
    
    Args:
        counts_list: List of count dictionaries
        labels: Labels for each result set
        title: Title for the plot
        figsize: Figure size as (width, height)
        colors: Optional list of colors for each bar group
        
    Returns:
        matplotlib.figure.Figure: The created figure
        
    Example:
        >>> sim_counts = {'00': 500, '11': 500}
        >>> hw_counts = {'00': 480, '01': 25, '10': 20, '11': 475}
        >>> fig = plot_comparison(
        ...     [sim_counts, hw_counts],
        ...     labels=['Simulator', 'Hardware'],
        ...     title='Simulator vs Hardware'
        ... )
    """
    if colors is None:
        colors = ['#6929C4', '#1192E8', '#005D5D', '#FA4D56']
    
    # Get all unique states
    all_states = set()
    for counts in counts_list:
        all_states.update(counts.keys())
    states = sorted(all_states)
    
    # Prepare data
    n_groups = len(counts_list)
    x = np.arange(len(states))
    width = 0.8 / n_groups
    
    fig, ax = plt.subplots(figsize=figsize)
    
    # Plot each group
    for i, (counts, label) in enumerate(zip(counts_list, labels)):
        values = [counts.get(state, 0) for state in states]
        offset = (i - n_groups/2 + 0.5) * width
        bars = ax.bar(
            x + offset,
            values,
            width,
            label=label,
            color=colors[i % len(colors)],
            edgecolor='white'
        )
    
    ax.set_xticks(x)
    ax.set_xticklabels([f'|{state}⟩' for state in states], fontsize=12)
    ax.set_xlabel('Measured State', fontsize=12)
    ax.set_ylabel('Count', fontsize=12)
    ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
    ax.legend()
    ax.yaxis.grid(True, linestyle='--', alpha=0.7)
    ax.set_axisbelow(True)
    
    plt.tight_layout()
    return fig


def plot_probability_distribution(
    counts: Dict[str, int],
    title: str = "Probability Distribution",
    figsize: tuple = (10, 6)
) -> plt.Figure:
    """
    Plot measurement results as a probability distribution.
    
    Shows probabilities instead of raw counts, useful for comparing
    results with different total shot counts.
    
    Args:
        counts: Dictionary mapping states to counts
        title: Title for the plot
        figsize: Figure size as (width, height)
        
    Returns:
        matplotlib.figure.Figure: The created figure
    """
    states = sorted(counts.keys())
    total = sum(counts.values())
    probabilities = [counts[state] / total for state in states]
    
    fig, ax = plt.subplots(figsize=figsize)
    
    x_pos = np.arange(len(states))
    bars = ax.bar(x_pos, probabilities, color='#1192E8', edgecolor='white')
    
    # Add probability labels
    for bar, prob in zip(bars, probabilities):
        height = bar.get_height()
        ax.annotate(
            f'{prob:.3f}',
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 3),
            textcoords="offset points",
            ha='center',
            va='bottom',
            fontsize=10
        )
    
    ax.set_xticks(x_pos)
    ax.set_xticklabels([f'|{state}⟩' for state in states], fontsize=12)
    ax.set_xlabel('State', fontsize=12)
    ax.set_ylabel('Probability', fontsize=12)
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_ylim(0, 1.1)
    ax.yaxis.grid(True, linestyle='--', alpha=0.7)
    ax.set_axisbelow(True)
    
    plt.tight_layout()
    return fig


def display_counts_table(counts: Dict[str, int]) -> str:
    """
    Format measurement counts as a readable text table.
    
    Useful for terminal output or logging.
    
    Args:
        counts: Dictionary mapping states to counts
        
    Returns:
        str: Formatted table string
        
    Example:
        >>> counts = {'00': 512, '11': 488}
        >>> print(display_counts_table(counts))
        ┌────────┬───────┬────────────┐
        │ State  │ Count │ Percentage │
        ├────────┼───────┼────────────┤
        │ |00⟩   │   512 │     51.2%  │
        │ |11⟩   │   488 │     48.8%  │
        └────────┴───────┴────────────┘
    """
    total = sum(counts.values())
    
    lines = [
        "┌────────┬───────┬────────────┐",
        "│ State  │ Count │ Percentage │",
        "├────────┼───────┼────────────┤"
    ]
    
    for state in sorted(counts.keys()):
        count = counts[state]
        percentage = (count / total) * 100
        lines.append(f"│ |{state}⟩".ljust(8) + f"│ {count:5d} │ {percentage:8.1f}%  │")
    
    lines.append("└────────┴───────┴────────────┘")
    lines.append(f"Total shots: {total}")
    
    return "\n".join(lines)


if __name__ == "__main__":
    # Demo visualization
    print("Visualization Demo\n")
    
    # Sample Bell state results
    counts = {'00': 512, '11': 488}
    
    print("Sample counts:", counts)
    print("\nText table:")
    print(display_counts_table(counts))
    
    # Create visualization
    print("\nCreating histogram...")
    fig = plot_results(counts, title="Bell State Measurement Demo")
    plt.show()
