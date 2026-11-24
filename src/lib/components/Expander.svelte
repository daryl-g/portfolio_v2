<script lang="ts">
	import type { Snippet } from 'svelte';

	// Expander props
	let {
		header = 'Expander',
		icon = '',
		bgColour = '#fff',
		borderColour = '#fff',
		headerColour = '#000',
		children
	}: {
		header?: string;
		icon?: string;
		borderColour?: string;
		headerColour?: string;
		bgColour?: string;
		children?: Snippet;
	} = $props();

	// Check expander state
	let expanded: boolean = $state(false);
</script>

<div
	class="expander"
	style:--border-colour={borderColour}
	style:--header-colour={headerColour}
	style:--bg-colour={bgColour}
>
	<button
		type="button"
		role="tab"
		class="expander-toggle"
		aria-expanded={expanded}
		aria-controls="expander-content"
		onclick={() => (expanded = !expanded)}
	>
		<div class="expander-header">
			{#if icon}
				<span class="material-symbols-outlined">{icon}</span>
			{/if}
			<h3>{header}</h3>
		</div>
		{#if !expanded}
			<span class="material-symbols-outlined">arrow_drop_down</span>
		{:else}
			<span class="material-symbols-outlined">arrow_drop_up</span>
		{/if}
	</button>

	{#if expanded && children}
		<div id="expander-content" class="expander-content" class:expanded>
			{@render children()}
		</div>
	{/if}
</div>

<style>
	.expander {
		width: 100%;
		height: fit-content;
	}

	.expander button {
		width: 100%;
		display: flex;
		flex-direction: row;
		justify-content: space-between;
		padding: 0.5rem 0.8rem;
		cursor: pointer;
		background: linear-gradient(45deg, var(--bg-colour) 0%, transparent 60%);
		border: 1px solid var(--border-colour);
		border-radius: 10px;
		transition:
			background-color 300ms ease,
			background 300ms ease;
	}

	.expander button[aria-expanded='true'] {
		background-color: var(--border-colour);
		border-bottom-left-radius: 0;
		border-bottom-right-radius: 0;
	}

	.expander-header {
		display: flex;
		flex-direction: row;
	}

	.expander-header h3 {
		color: var(--header-colour);
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 700;
		font-size: 1.3rem;
	}

	.expander-toggle span {
		color: var(--header-colour);
		font-size: 2rem;
	}

	.expander-content {
		padding: 0.5rem 0.8rem;
		border: 1px solid var(--border-colour);
		border-top: none;
		border-bottom-left-radius: 10px;
		border-bottom-right-radius: 10px;
		overflow: hidden;
		font-family: 'Open Sans', system-ui, sans-serif;
	}
</style>
