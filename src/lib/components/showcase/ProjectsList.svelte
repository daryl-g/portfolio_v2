<script lang="ts">
	// Custom component
	import OptaForum from './data-analysis/OptaForum.svelte';
	import FootballAustralia from './data-analysis/FootballAustralia.svelte';
	import Expander from '#lib/components/Expander.svelte';
</script>

<div class="many-things-i-worked-on">
	<OptaForum />
	<FootballAustralia />
	<Expander header={'Stenhousemuir FC'} bgColour={'#650e11'} headerColour={'#f69325'}></Expander>
	<Expander header={'Brisbane Roar FC'} bgColour={'#ff6000'} headerColour={'#fff'}></Expander>
	<Expander header={'Melbourne Knights FC'} bgColour={'#ee1a1a'} headerColour={'#fff'}></Expander>
	<Expander header={'VTVCab - On Sports'} bgColour={'#ec1c24'} headerColour={'#fff'}></Expander>
	<Expander header={'Brisbane Olympic FC'} bgColour={'#b20f0f'} headerColour={'#fff'}></Expander>
</div>

<style>
	/* Data analysis content styling */
	.many-things-i-worked-on {
		width: 100%;
		display: flex;
		flex-direction: column;
		gap: 1.5rem;
		overflow-y: scroll;
	}

	:global(.many-things-i-worked-on h2) {
		width: fit-content;
		padding: 0.4rem 1rem;
		border-radius: 20px;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: 1.3rem;
		text-align: center;
	}

	:global(.many-things-i-worked-on h3) {
		color: #fff;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 500;
		font-size: 1.2rem;
	}

	:global(.many-things-i-worked-on p),
	:global(.many-things-i-worked-on a) {
		color: #fff;
		font-family: 'Inter', system-ui, sans-serif;
		font-weight: 400;
		font-size: 1.05rem;
	}

	:global(.collaborators-header) {
		background-color: #9ece6a;
	}

	:global(.background-header) {
		background-color: #ff9e64;
	}

	:global(.research-header) {
		background-color: #bb9af7;
	}

	:global(.effects-header) {
		background-color: #73daca;
	}

	/* Section styling */
	:global(.project-thingies) {
		display: flex;
		flex-direction: column;
		gap: 1.2rem;
		margin: 0.8rem 0.2rem;
	}

	:global(.project-thingies img) {
		height: 100%;
	}

	:global(.project-artifacts) {
		display: flex;
		flex-direction: row;
		gap: 0.7rem;
		overflow: scroll;
	}

	:global(.collaborators-list),
	:global(.constraints-list) {
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
	}

	:global(.project-contents) {
		display: flex;
		flex-direction: column;
		gap: 0.7rem;
	}

	:global(.project-effects) {
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
	}

	:global(.project-effects img) {
		border-radius: 20px;
	}

	@media (min-width: 1024px) {
		:global(.project-thingies) {
			flex-direction: row;
		}

		:global(.project-thingies img) {
			height: fit-content;
		}

		:global(.project-artifacts) {
			width: 35%;
			flex-direction: column;
		}

		:global(.project-contents) {
			width: 65%;
		}

		:global(.project-effects) {
			flex-direction: row;
		}
	}
</style>
