<script lang="ts">
	// Custom components
	import Discord from '$lib/components/contact/Discord.svelte';
	import Mail from '$lib/components/contact/Mail.svelte';
	import Bluesky from '$lib/components/contact/Bluesky.svelte';
</script>

<div class="contact-content">
	<div class="contact-grid">
		<Discord />
		<Mail />
		<Bluesky />
	</div>
</div>

<style>
	.contact-content {
		display: flex;
		flex-direction: column;
	}

	.contact-grid {
		display: grid;
		border-radius: 20px;
	}

	.contact-grid {
		flex: 1;
		gap: 1rem;
		align-content: center;
		margin-inline: auto;
	}

	/* Responsive layout */
	@media (min-width: 1080px) {
		.contact-content {
			width: 80dvw;
			margin-inline: auto;
		}
		.contact-grid {
			width: 50dvw;
			min-height: 95dvh;
			grid-template-rows: repeat(2, auto);
			grid-template-columns: repeat(2, 1fr);
		}
	}
	@media (max-width: 1079px) {
		.contact-grid {
			width: 90%;
			margin-top: 3rem;
			grid-template-rows: repeat(3, auto);
			grid-template-columns: auto;
		}
	}
</style>
