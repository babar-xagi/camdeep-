<script lang="ts">
	import { onMount } from 'svelte';
	import { apiGet } from '#lib/api';

	type FAQ = { id: number; question: string; answer: string; category: string | null };
	let faqs = $state<FAQ[]>([]);
	let error = $state('');

	onMount(async () => {
		try {
			faqs = await apiGet<FAQ[]>('/faqs');
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to load FAQs.';
		}
	});
</script>

<section class="mx-auto max-w-3xl px-4 py-16">
	<h1 class="text-5xl">FAQ</h1>
	{#if error}<p class="mt-8 text-red-700">{error}</p>{/if}
	<div class="mt-8 space-y-4">
		{#each faqs as faq}
			<details class="rounded-2xl border border-navy/10 p-5">
				<summary class="cursor-pointer font-semibold">{faq.question}</summary>
				<p class="mt-3 text-navy/75">{faq.answer}</p>
			</details>
		{/each}
	</div>
</section>
